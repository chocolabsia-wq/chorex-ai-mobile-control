#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0
"""Cross-platform Chorex CLI (macOS, Windows, Linux) for 'Connect a computer'."""

from __future__ import annotations

import argparse
import json
import os
import platform
import shutil
import subprocess
import sys
import urllib.error
import urllib.request
from pathlib import Path

CONFIG_DIR = Path.home() / ".chorex"
CONFIG_FILE = CONFIG_DIR / "connection.json"
DEFAULT_PACKAGES = [
    "com.rovalthia.chorex",
    "com.rovalthia.chorex.dev",
    "com.rovalthia.chorex.logs",
]


def find_adb() -> str:
    found = shutil.which("adb")
    if found:
        return found
    home = Path.home()
    system = platform.system()
    candidates: list[Path] = []
    if system == "Windows":
        local = os.environ.get("LOCALAPPDATA", "")
        if local:
            candidates.append(Path(local) / "Android" / "Sdk" / "platform-tools" / "adb.exe")
        candidates.append(home / "AppData" / "Local" / "Android" / "Sdk" / "platform-tools" / "adb.exe")
    elif system == "Darwin":
        candidates.extend([
            home / "Library" / "Android" / "sdk" / "platform-tools" / "adb",
            Path("/opt/homebrew/bin/adb"),
            Path("/usr/local/bin/adb"),
        ])
    else:
        candidates.extend([
            home / "Android" / "Sdk" / "platform-tools" / "adb",
            Path("/usr/bin/adb"),
            Path("/usr/local/bin/adb"),
        ])
    for c in candidates:
        if c.is_file():
            return str(c)
    raise RuntimeError(
        "adb not found on PATH or standard Android SDK locations. "
        "Install Android platform-tools and add adb to PATH."
    )


def run_adb(adb: str, args: list[str], serial: str | None = None) -> subprocess.CompletedProcess[str]:
    cmd = [adb]
    if serial:
        cmd.extend(["-s", serial])
    cmd.extend(args)
    return subprocess.run(cmd, capture_output=True, text=True, check=False)


def http_json(method: str, url: str, token: str, payload: dict | None = None) -> dict:
    headers = {
        "Accept": "application/json",
        "Authorization": f"Bearer {token}",
    }
    data = None
    if payload is not None:
        headers["Content-Type"] = "application/json"
        data = json.dumps(payload).encode("utf-8")
    req = urllib.request.Request(url, data=data, headers=headers, method=method)
    try:
        with urllib.request.urlopen(req, timeout=15) as resp:
            raw = resp.read().decode("utf-8")
            return json.loads(raw) if raw.strip() else {}
    except urllib.error.HTTPError as e:
        body = e.read().decode("utf-8", errors="replace")
        raise RuntimeError(f"HTTP {e.code} from {url}: {body}") from e
    except urllib.error.URLError as e:
        raise RuntimeError(f"Cannot reach {url}: {e.reason}") from e


def save_connection(conn: dict) -> None:
    CONFIG_DIR.mkdir(parents=True, exist_ok=True)
    CONFIG_FILE.write_text(json.dumps(conn, indent=2) + "\n", encoding="utf-8")
    if platform.system() != "Windows":
        try:
            os.chmod(CONFIG_FILE, 0o600)
        except OSError:
            pass


def load_connection() -> dict:
    if not CONFIG_FILE.is_file():
        raise RuntimeError("Not connected. Run `chorex connect` first.")
    return json.loads(CONFIG_FILE.read_text(encoding="utf-8"))


def parse_usb_info(output: str) -> dict:
    start = output.find("{")
    end = output.rfind("}")
    if start < 0 or end <= start:
        raise RuntimeError(f"Unexpected output from phone USB script:\n{output.strip()}")
    return json.loads(output[start : end + 1])


def connect_usb(serial: str | None, package: str | None) -> int:
    adb = find_adb()
    pkgs = [package] if package else DEFAULT_PACKAGES
    last_err = ""
    info = None
    used_pkg = None
    for pkg in pkgs:
        script_path = f"/sdcard/Android/data/{pkg}/files/connect-computer.sh"
        res = run_adb(adb, ["shell", "sh", script_path], serial=serial)
        combined = (res.stdout + "\n" + res.stderr).strip()
        if res.returncode == 0 and "{" in res.stdout:
            info = parse_usb_info(res.stdout)
            used_pkg = pkg
            break
        last_err = combined
    if info is None:
        raise RuntimeError(f"Failed to start USB connection via ADB:\n{last_err}")

    port = int(info["port"])
    fwd = run_adb(adb, ["forward", f"tcp:{port}", f"tcp:{port}"], serial=serial)
    if fwd.returncode != 0:
        raise RuntimeError(f"adb forward failed: {(fwd.stdout + fwd.stderr).strip()}")

    api_url = info["api_url"].rstrip("/")
    token = info["token"]
    status = http_json("GET", api_url, token)

    save_connection({
        "mode": "usb",
        "package": used_pkg,
        "serial": serial,
        "port": port,
        "api_url": api_url,
        "mcp_url": info["url"],
        "token": token,
    })
    print(f"Connected over USB ({used_pkg}, port {port})")
    print(f"Server version: {status.get('server_version', '?')}")
    print(f"Capabilities: {', '.join(status.get('capabilities', []))}")
    print(f"API: {api_url}")
    print(f"MCP: {info['url']}")
    return 0


def connect_remote(url: str, token: str) -> int:
    base = url.strip().rstrip("/")
    if not base.endswith("/api/v1"):
        api_url = f"{base}/api/v1"
        mcp_url = f"{base}/mcp"
    else:
        api_url = base
        mcp_url = base[:-7] + "/mcp"
    status = http_json("GET", api_url, token)
    save_connection({
        "mode": "network",
        "api_url": api_url,
        "mcp_url": mcp_url,
        "token": token,
    })
    print(f"Connected to {api_url}")
    print(f"Server version: {status.get('server_version', '?')}")
    print(f"Capabilities: {', '.join(status.get('capabilities', []))}")
    print(f"MCP: {mcp_url}")
    return 0


def resolve_token(args: argparse.Namespace) -> str:
    if args.token:
        return args.token.strip()
    if args.token_file:
        p = Path(args.token_file).expanduser()
        if not p.is_file():
            raise RuntimeError(f"Token file not found: {p}")
        return p.read_text(encoding="utf-8").strip()
    env = os.environ.get("CHOREX_TOKEN", "").strip()
    if env:
        return env
    raise RuntimeError("Provide --token-file <path>, --token <token>, or set CHOREX_TOKEN.")


def cmd_connect(args: argparse.Namespace) -> int:
    if args.url:
        token = resolve_token(args)
        return connect_remote(args.url, token)
    return connect_usb(args.serial, args.package)


def cmd_disconnect(args: argparse.Namespace) -> int:
    conn = load_connection()
    if conn.get("mode") == "usb":
        adb = find_adb()
        pkg = conn.get("package", DEFAULT_PACKAGES[0])
        script_path = f"/sdcard/Android/data/{pkg}/files/connect-computer.sh"
        res = run_adb(adb, ["shell", "sh", script_path, "off"], serial=conn.get("serial"))
        print((res.stdout or res.stderr).strip())
    if CONFIG_FILE.is_file():
        CONFIG_FILE.unlink()
    print("Disconnected.")
    return 0


def cmd_status(_: argparse.Namespace) -> int:
    conn = load_connection()
    status = http_json("GET", conn["api_url"], conn["token"])
    print(json.dumps(status, indent=2, ensure_ascii=False))
    return 0


def cmd_tasks(_: argparse.Namespace) -> int:
    conn = load_connection()
    res = http_json("GET", f"{conn['api_url']}/tasks", conn["token"])
    print(json.dumps(res, indent=2, ensure_ascii=False))
    return 0


def cmd_run(args: argparse.Namespace) -> int:
    conn = load_connection()
    res = http_json("POST", f"{conn['api_url']}/tasks", conn["token"], {"goal": args.goal})
    print(json.dumps(res, indent=2, ensure_ascii=False))
    return 0


def cmd_mcp_config(_: argparse.Namespace) -> int:
    conn = load_connection()
    cfg = {
        "mcpServers": {
            "chorex": {
                "type": "http",
                "url": conn["mcp_url"],
                "headers": {"Authorization": f"Bearer {conn['token']}"},
            }
        }
    }
    print(json.dumps(cfg, indent=2))
    return 0


def main() -> int:
    ap = argparse.ArgumentParser(prog="chorex", description="Chorex CLI for macOS, Windows, and Linux")
    sub = ap.add_subparsers(dest="cmd", required=True)

    p_conn = sub.add_parser("connect", help="Connect to Chorex over USB (ADB) or Wi-Fi/VPN/Relay")
    p_conn.add_argument("--url", help="Phone or gateway URL (e.g. http://192.168.1.50:8765)")
    p_conn.add_argument("--token-file", help="Path to private token file")
    p_conn.add_argument("--token", help="Bearer token (or set CHOREX_TOKEN)")
    p_conn.add_argument("--serial", "-s", help="ADB device serial (USB mode)")
    p_conn.add_argument("--package", help="Android package name (default: com.rovalthia.chorex)")
    p_conn.set_defaults(func=cmd_connect)

    p_disc = sub.add_parser("disconnect", help="Disconnect and turn off USB access")
    p_disc.set_defaults(func=cmd_disconnect)

    p_st = sub.add_parser("status", help="Check connection status and server capabilities")
    p_st.set_defaults(func=cmd_status)

    p_tk = sub.add_parser("tasks", help="List recent tasks on the phone")
    p_tk.set_defaults(func=cmd_tasks)

    p_run = sub.add_parser("run", help="Start a task on the phone")
    p_run.add_argument("goal", help="Instruction for Chorex")
    p_run.set_defaults(func=cmd_run)

    p_mcp = sub.add_parser("mcp-config", help="Print MCP client configuration JSON")
    p_mcp.set_defaults(func=cmd_mcp_config)

    args = ap.parse_args()
    try:
        return args.func(args)
    except Exception as e:
        print(f"chorex: {e}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())

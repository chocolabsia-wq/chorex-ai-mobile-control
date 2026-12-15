# Chorex CLI Quickstart Guide (macOS, Windows, and Linux)

[Español](agent-quickstart.es.md) | English

Connect your computer (macOS, Windows, or Linux) to **Chorex** on your phone so Chorex can control both your phone and laptop via `chorex connect`, REST API, and MCP.

Repository: `https://github.com/chocolabsia-wq/chorex-ai-mobile-control`

---

## Prerequisites
- **Python 3.9+** (`python3` on macOS/Linux, `python` on Windows).
- **Android Platform-Tools (`adb`)** for USB mode:
  - **macOS**: `brew install android-platform-tools`
  - **Linux (Ubuntu/Debian)**: `sudo apt install android-tools-adb`
  - **Windows**: `winget install Google.PlatformTools`

---

## 1. Install `chorex` on your computer

### macOS & Linux
```sh
git clone https://github.com/chocolabsia-wq/chorex-ai-mobile-control.git
cd chorex-ai-mobile-control
sh tools/chorex-cli/install.sh
```

### Windows (PowerShell)
```powershell
git clone https://github.com/chocolabsia-wq/chorex-ai-mobile-control.git
cd chorex-ai-mobile-control
powershell -ExecutionPolicy Bypass -File tools\chorex-cli\install.ps1
```

---

## 2. Connect your phone and laptop

On your phone open: **Chorex › Settings › Advanced › Connect a computer**.

### Option A: USB (Recommended)
1. Plug in your phone via USB and authorize **USB Debugging**.
2. On macOS, Windows, or Linux run:
```sh
chorex connect
```

### Option B: Wi-Fi / Private VPN / Remote Relay
1. Enable **Wi-Fi and private networks** on the phone and save the token to a private file (e.g. `~/.chorex/token`).
2. Run:
```sh
chorex connect --url http://<PHONE-IP>:8765 --token-file ~/.chorex/token
```

---

## 3. Useful commands
- `chorex status` — Check connection status and phone capabilities.
- `chorex tasks` — List recent tasks on the phone.
- `chorex run "Open YouTube and search music"` — Submit a task to the phone.
- `chorex mcp-config` — Print the JSON configuration for your MCP client.
- `chorex disconnect` — Disconnect and turn off USB access.

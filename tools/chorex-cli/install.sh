#!/usr/bin/env sh
# Install chorex CLI on macOS and Linux
set -eu
SRC_DIR="$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)"
BIN_DIR="$HOME/.local/bin"
LIB_DIR="$HOME/.chorex/bin"
mkdir -p "$BIN_DIR" "$LIB_DIR"
cp "$SRC_DIR/chorex.py" "$LIB_DIR/chorex.py"
cp "$SRC_DIR/chorex" "$BIN_DIR/chorex"
chmod +x "$BIN_DIR/chorex" "$LIB_DIR/chorex.py"
echo "Installed chorex to $BIN_DIR/chorex"
case ":${PATH}:" in
  *":$BIN_DIR:"*) ;;
  *) echo "Add to PATH: export PATH=\"$BIN_DIR:\$PATH\"" ;;
esac

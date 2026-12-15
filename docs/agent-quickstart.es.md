# Guía rápida de instalación de Chorex CLI (macOS, Windows y Linux)

Conecta tu ordenador (macOS, Windows o Linux) con **Chorex** en tu teléfono para controlar el celular y la laptop mediante `chorex connect`, la API REST y MCP.

Repositorio oficial: `https://github.com/chocolabsia-wq/chorex-ai-mobile-control`

---

## Requisitos previos
- **Python 3.9+** instalado en tu ordenador (`python3` en macOS/Linux, `python` o `py -3` en Windows).
- **Android Platform-Tools (`adb`)** para conexión por USB:
  - **macOS**: `brew install android-platform-tools`
  - **Linux (Ubuntu/Debian)**: `sudo apt install android-tools-adb`
  - **Windows**: `winget install Google.PlatformTools`

---

## 1. Instalar `chorex` en tu ordenador

### macOS y Linux
```sh
git clone https://github.com/chocolabsia-wq/chorex-ai-mobile-control.git
cd chorex-ai-mobile-control
sh tools/chorex-cli/install.sh
```
*(Asegúrate de tener `~/.local/bin` en tu `PATH`: `export PATH="$HOME/.local/bin:$PATH"`).*

### Windows (PowerShell)
```powershell
git clone https://github.com/chocolabsia-wq/chorex-ai-mobile-control.git
cd chorex-ai-mobile-control
powershell -ExecutionPolicy Bypass -File tools\chorex-cli\install.ps1
```
*(Reinicia la terminal si `PATH` se actualizó por primera vez).*

---

## 2. Conectar el teléfono y la laptop

En tu teléfono abre: **Chorex › Configuración › Avanzado › Conectar un ordenador**.

### Opción A: Por USB (recomendado)
1. Conecta el teléfono por USB y autoriza la **Depuración por USB**.
2. En tu macOS, Windows o Linux ejecuta:
```sh
chorex connect
```
Esto inicia el servicio en el teléfono, configura `adb forward`, verifica `/api/v1` y guarda la sesión.

### Opción B: Por Wi-Fi / VPN privada / Pasarela remota
1. Activa **Wi-Fi y redes privadas** en el teléfono y copia el token a un archivo privado (ej. `~/.chorex/token`).
2. Ejecuta:
```sh
chorex connect --url http://<IP-DEL-TELEFONO>:8765 --token-file ~/.chorex/token
```

---

## 3. Comandos útiles
- `chorex status` — Ver estado y capacidades del teléfono conectado.
- `chorex tasks` — Listar tareas recientes.
- `chorex run "Abre TikTok y reproduce un video"` — Enviar una orden al teléfono.
- `chorex mcp-config` — Obtener la configuración JSON para conectar tu cliente MCP (Claude, Cursor, Antigravity, etc.).
- `chorex disconnect` — Cerrar la sesión y apagar el acceso USB.

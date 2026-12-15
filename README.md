<p align="center">
  <img src="docs/media/logo.png" width="96" alt="Chorex" />
</p>

<h1 align="center">Chorex</h1>

<p align="center">
  <strong>Android 上的自主 AI 助手：看得懂屏幕、会操作手机、也能连接电脑（macOS / Windows / Linux）协同工作。</strong>
</p>

<p align="center">
  简体中文 · <a href="docs/agent-quickstart.es.md">Español</a> · <a href="docs/agent-quickstart.en.md">English</a>
</p>

---

## Chorex 能做什么

- **自主操作手机 App**：理解你的自然语言指令，自动打开应用、识别界面按钮、滑动、输入文字、点击并完成多步骤任务。
- **多模态超级视觉**：直接看懂你发送的**图片/截图**、**PDF 文档**、**文本/表格/代码文件**与**视频关键帧**，结合屏幕无障碍树做出自主决策。
- **跨设备协同（手机 + 电脑）**：通过 **USB**、**Wi-Fi / 私有网络**或**远程网关**，在 **macOS、Windows 和 Linux** 上用 `chorex connect` 或 MCP 客户端直接向手机派发任务。
- **严格单请求队列**：同一对话支持上千条连续提问，发送期间自动锁定发送按钮，避免误触重复提交。
- **真实、有温度的交互**：支持语音长按输入、实时语音通话、持久记忆与任务进度实时展示。

<p align="center">
  <img src="docs/media/guide/chorex-guide-video.webp" width="320" alt="Chorex 操作演示" />
</p>

> 实机录屏完整演示：[下载 / 查看 `chorex-demo.mp4`](docs/media/guide/chorex-demo.mp4)

### 真实场景演示

| 手机端自动点单 / 下单 | 屏幕问答与即时回复 | 微信 / 社交消息协同 |
| :---: | :---: | :---: |
| <img src="docs/media/readme/app-capsule-order.webp" width="220" /> | <img src="docs/media/readme/ask-screen-reply.webp" width="220" /> | <img src="docs/media/readme/remote-wechat.webp" width="220" /> |

| 自动跳过开屏广告 | 教学技能（Teach Skill） | 电脑远程控制手机 |
| :---: | :---: | :---: |
| <img src="docs/media/readme/skip-splash-ad.webp" width="220" /> | <img src="docs/media/readme/teach-skill.webp" width="220" /> | <img src="docs/media/readme/remote-computer.webp" width="220" /> |

---

## 界面与每个按钮使用指南（带箭头图解）

### 1. 主对话界面（Chat）
<p align="center">
  <img src="docs/media/guide/01-chat-annotated.png" width="340" alt="主对话界面按钮说明" />
</p>

- **顶部模型标签**：查看或切换当前对话使用的 AI 模型（主模型 / 视觉模型）。
- **消息输入框**：输入任何问题、指令、数学计算或跨 App 任务。
- **`＋` 按钮**：添加照片、截图、PDF、文档或视频进行分析与处理。
- **发送按钮（↑）/ 停止按钮（■）**：发送当前消息；在 AI 回复或执行任务期间，发送按钮会自动锁定并切换为停止按钮，防止重复发送。
- **按住说话 / 语音通话**：长按即可语音输入，松开直接发送，或进入实时语音对话。

### 2. 侧边栏与多对话管理（Drawer）
<p align="center">
  <img src="docs/media/guide/02-drawer-annotated.png" width="340" alt="侧边栏说明" />
</p>

- **新建对话**：随时开启新会话（同一对话也支持连续发送上千条消息）。
- **项目 / 文件夹**：把相关对话归类到同一项目空间中。
- **搜索与设置入口**：快速查找历史记录，或点击左下角进入 **设置**。

### 3. 设置总览（Settings）
<p align="center">
  <img src="docs/media/guide/03-settings-annotated.png" width="340" alt="设置总览" />
</p>

- **模型与账号登录**：进入后选择服务商（如 NVIDIA NIM、OpenAI、Anthropic、Google 等），填写 API Key 或登录账号即可完成注册与激活。
- **手机操作**：配置无障碍与悬浮窗权限，让 Chorex 真正接管屏幕。
- **用量与预算**：随时查看当前对话与每日 Token 消耗、限额及模型使用明细（也可直接在聊天中询问 Chorex：“我现在用了多少额度？”）。

### 4. 开启完全手机控制（Phone Control）
<p align="center">
  <img src="docs/media/guide/04-phone-control-annotated.png" width="340" alt="手机操作设置" />
</p>

1. 打开 **无障碍服务（Accessibility）** 中的 **Chorex**，允许其读取界面元素并执行点击、滑动、输入与系统按键（返回、主页、多任务、回车）。
2. 开启 **显示在其他应用上层（悬浮窗）**，用于显示 MIKA 执行进度与悬浮控制球。
3. 允许 **通知权限**，确保后台任务状态与确认卡片及时送达。

### 5. 高级设置与功能入口（Advanced）
<p align="center">
  <img src="docs/media/guide/05-settings-bottom-annotated.png" width="340" alt="设置底部选项" />
  <img src="docs/media/guide/06-advanced-annotated.png" width="340" alt="高级设置" />
</p>

- 在设置底部进入 **高级（Advanced）**，可配置手机目录访问、自动化策略与 **连接电脑（Connect a computer）**。

### 6. 连接电脑（macOS / Windows / Linux）
<p align="center">
  <img src="docs/media/guide/07-computer-access-annotated.png" width="340" alt="连接电脑界面" />
</p>

---

## 电脑端安装与 `chorex connect`（macOS / Windows / Linux）

### 前置要求
- **Python 3.9+**（macOS/Linux 使用 `python3`，Windows 使用 `python` 或 `py -3`）
- **Android Platform-Tools (`adb`)**：
  - **macOS**: `brew install android-platform-tools`
  - **Windows (PowerShell)**: `winget install Google.PlatformTools`
  - **Linux (Ubuntu/Debian)**: `sudo apt update && sudo apt install -y android-tools-adb`

### 安装 CLI

**macOS / Linux：**
```bash
git clone https://github.com/chocolabsia-wq/chorex-ai-mobile-control.git
cd chorex-ai-mobile-control
sh tools/chorex-cli/install.sh
```

**Windows (PowerShell)：**
```powershell
git clone https://github.com/chocolabsia-wq/chorex-ai-mobile-control.git
cd chorex-ai-mobile-control
powershell -ExecutionPolicy Bypass -File tools\chorex-cli\install.ps1
```

### 连接方式
1. **USB 直连（推荐）**：手机打开 USB 调试并用数据线连接电脑，运行：
   ```bash
   chorex connect
   ```
2. **Wi-Fi / 私有网络**：在手机「连接电脑」中开启网络访问并复制 Token 到本地文件，运行：
   ```bash
   chorex connect --url http://<手机IP>:8765 --token-file ~/.chorex/token
   ```

### 常用电脑端命令
- `chorex status` — 查看手机连接状态与已开启的能力
- `chorex tasks` — 查看手机端最近任务列表
- `chorex run "打开 TikTok 搜索编程教程并总结"` — 从电脑直接给手机派发任务
- `chorex mcp-config` — 生成标准 MCP 客户端 JSON 配置
- `chorex disconnect` — 断开连接并关闭 USB 监听

---

## 负责任地使用与安全提示

- **敏感操作确认**：涉及付款、转账、删除账号或重要确认时，Chorex 会暂停并弹出确认卡片，由你亲自点击确认。
- **凭证与 Token 保护**：API Key 与连接电脑的 Token 仅保存在本机，请勿公开分享或在公共聊天中粘贴。
- **随时查看用量**：在 **设置 › 用量与预算** 或直接对 Chorex 提问即可了解当前已用 Token 与剩余限额。

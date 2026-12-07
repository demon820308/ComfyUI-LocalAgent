# ComfyUI-LocalAgent

A 100% protocol-compatible local backend for ComfyUI's built-in Agent panel. Run the native Agent sidebar completely locally with your own OpenAI-compatible or Anthropic APIs — no Comfy Cloud account required.

## Features

- **Native Agent Panel Activation**: Activates ComfyUI's built-in Agent panel (`state=ready`) with a local auth & consent shim.
- **Multi-Provider LLM Support**: Supports both **OpenAI-compatible** APIs (OpenAI, DeepSeek, Ollama, OpenRouter, etc.) and **Anthropic** APIs (Claude, MiniMax, etc.) with automatic `/models` fetching, quick model switching in the composer, and a toggleable **Thinking Mode** with budget control.
- **Real-Time Canvas Editing (Yjs CRDT)**: Uses `pycrdt` to emit native `@comfyorg/comfy-multi-player` v5 CRDT updates over WebSocket so node additions, wiring, widget edits, and deletions appear live on your canvas.
- **Local ComfyUI Tools**: Inspect canvas & selected nodes, search installed custom nodes (`search_nodes`, `get_node_info`), list local models (`list_models`), read attachments/media (`read_asset`, `probe_media`), manage tabs & saved workflows, and run workflows with approval or auto-run modes.
- **SQLite Persistence, Skills & Long-Term Memory**: Stores threads, messages, memories, and custom `/skill` packs (including one-click GitHub `SKILL.md` import) locally in `data/local_agent.db`.

## Installation

### Option 1: Comfy Registry / ComfyUI-Manager

```bash
comfy node install comfyui-localagent
```

Or search for **ComfyUI LocalAgent** in ComfyUI-Manager.

### Option 2: Manual Git Clone

```bash
cd ComfyUI/custom_nodes
git clone https://github.com/demon820308/ComfyUI-LocalAgent.git
cd ComfyUI-LocalAgent
pip install -r requirements.txt
```

Restart ComfyUI after installation.

---

## 中文说明

**ComfyUI-LocalAgent** 是专为 ComfyUI 内置 Agent 面板打造的本地后端扩展，无需登录 Comfy Cloud，即可直接接入你自己的 OpenAI 兼容或 Anthropic 协议大模型，并在本地实时读写画布、管理工作流与技能包。

### 核心功能
- **无缝启用内置 Agent 面板**：自动注册本地 Agent 路由与 WebSocket 事件流，开箱即用。
- **多模型配置与快速切换**：
  - 支持 **OpenAI 兼容 API**（GPT / DeepSeek / Ollama / OpenRouter 等）与 **Anthropic API**（Claude / MiniMax 等）。
  - 支持一键拉取模型列表、对话输入框内快捷切换模型，以及**思考模式（Thinking）开关与预算配置**。
- **实时画布编辑（Yjs CRDT）**：基于 `pycrdt` 实时同步节点增删、连线、参数修改与撤销重做，操作即时呈现在 ComfyUI 画布上。
- **本地工具集**：支持查询已安装节点与本地模型目录、查看画布与选中节点、读取附件/媒体信息、切换/加载本地工作流，以及在询问/自动模式下运行工作流。
- **本地持久化与技能包**：聊天记录、长期记忆与自定义 `/skill` 技能包（支持粘贴 GitHub 链接一键导入 `SKILL.md`）全部保存在本地 `data/local_agent.db`，配置保存在 `data/config.json`（均不上传）。

### 使用方式
1. 安装后重启 ComfyUI，打开右侧 **YoYo Agent** 面板。
2. 点击面板右上角 **齿轮图标** 打开模型设置，选择接口协议、填写 `Base URL` / `API Key` / 模型名（可按需开关思考模式），点击 **保存并启用** 即可开始对话。
3. 点击聊天区左上角的 **历史记录图标** 可随时查看或切换历史会话。

### 项目说明与许可证
- 本项目为原创本地工程扩展，独立实现 ComfyUI 官方内置 Agent 前端的本地 HTTP/WebSocket 与 CRDT 通信协议。
- 采用 [MIT License](LICENSE) 开源。

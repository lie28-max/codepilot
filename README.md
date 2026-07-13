# CodePilot

> AI 智能代码助手 — 全栈 Vibe Coding 项目

一个基于 React + FastAPI + 多 AI 服务的全栈代码助手平台，支持代码审查、解释、重构、Bug检测、代码生成和多轮对话。

![Tech Stack](https://img.shields.io/badge/React-18-blue?logo=react) ![Tech Stack](https://img.shields.io/badge/FastAPI-0.115-green?logo=fastapi) ![Tech Stack](https://img.shields.io/badge/AI-7_Providers-purple)

---

## 功能列表

| 功能 | 说明 | 输入 |
|------|------|------|
| **代码审查** | 分析代码质量、安全风险、最佳实践 | 代码 |
| **代码解释** | 逐行解释代码逻辑和设计思路 | 代码 |
| **代码重构** | 优化结构、提升可读性和性能 | 代码 + 可选方向 |
| **Bug 检测** | 查找潜在 Bug 和逻辑错误 | 代码 |
| **代码生成** | 根据自然语言描述生成完整代码 | 需求描述 |
| **AI 对话** | 多轮对话，随时提问编程问题 | 自由对话 |

### 支持的 AI 服务（7 个）

| 服务 | 免费额度 | 注册链接 | 说明 |
|------|---------|----------|------|
| **Ollama** | 完全免费 | [ollama.com](https://ollama.com/) | 本地运行，无需 API Key |
| **SiliconFlow** | 送 14 元 + 部分模型永久免费 | [cloud.siliconflow.cn](https://cloud.siliconflow.cn/) | 国内访问快，模型丰富 |
| **Groq** | 免费额度充足 | [console.groq.com](https://console.groq.com/) | 速度最快（LPU 芯片） |
| **DeepSeek** | 送 500 万 token | [platform.deepseek.com](https://platform.deepseek.com/) | 国产顶级模型 |
| **智谱 GLM** | GLM-4 Flash 免费 | [open.bigmodel.cn](https://open.bigmodel.cn/) | 国产老牌 AI |
| **通义千问** | 送 100 万 token | [dashscope.console.aliyun.com](https://dashscope.console.aliyun.com/) | 阿里云出品 |
| **OpenAI** | 付费 | [platform.openai.com](https://platform.openai.com/) | GPT-4o 系列 |

### 技术亮点

- **多 Provider 切换**: 一键切换 7 个 AI 服务，前端下拉选择
- Monaco Editor（VS Code 同款编辑器）支持语法高亮
- 支持 14+ 种编程语言
- Markdown 渲染的 AI 输出
- 一键复制结果
- 暗色主题设计
- 本地 + 云端自由选择

---

## 快速开始

### 环境要求

- **Node.js** >= 18
- **Python** >= 3.10
- **Ollama**（可选，用本地模型时需要）

### 第一步：启动后端

```bash
cd backend
python -m venv venv

# Windows:
venv\Scripts\activate
# macOS/Linux:
source venv/bin/activate

pip install -r requirements.txt
uvicorn main:app --reload --port 8000
```

### 第二步：启动前端

```bash
cd frontend
npm install
npm run dev
```

### 第三步：打开浏览器

访问 `http://localhost:5173`

打开后在顶部选择 AI 服务和模型，即可开始使用。**无需任何 API Key 就能用 Ollama 本地模型。**

---

## API 配置详解

### 方式一：Ollama 本地（默认，零配置）

```bash
# 安装 Ollama
# Windows: https://ollama.com/download

# 拉取模型
ollama pull qwen3:8b

# 启动服务
ollama serve
```

前端选择 "Ollama（本地）" 即可，无需任何配置。

### 方式二：云端 API（推荐，效果更好）

设置对应的环境变量即可。可以同时设置多个，前端随时切换。

```bash
# Windows PowerShell:
$env:SILICONFLOW_API_KEY = "sk-xxx"
$env:GROQ_API_KEY = "gsk_xxx"
$env:DEEPSEEK_API_KEY = "sk-xxx"
$env:ZHIPU_API_KEY = "xxx.xxx"
$env:TONGYI_API_KEY = "sk-xxx"

# 然后启动后端
uvicorn main:app --reload --port 8000
```

```bash
# Linux/macOS:
export SILICONFLOW_API_KEY="sk-xxx"
export GROQ_API_KEY="gsk_xxx"
export DEEPSEEK_API_KEY="sk-xxx"
export ZHIPU_API_KEY="xxx.xxx"
export TONGYI_API_KEY="sk-xxx"
```

### 各平台 API Key 获取指南

#### 1. SiliconFlow 硅基流动（推荐国内用户）

1. 打开 https://cloud.siliconflow.cn/
2. 注册账号（手机号即可）
3. 进入「API 密钥」页面，创建密钥
4. 复制 `sk-xxx` 格式的密钥
5. 设置环境变量 `SILICONFLOW_API_KEY`

> 注册即送 14 元额度，Qwen2.5-7B 和 Llama3-8B 模型永久免费

#### 2. Groq（速度最快）

1. 打开 https://console.groq.com/
2. 注册/登录
3. 进入 API Keys 页面，创建密钥
4. 复制 `gsk_xxx` 格式的密钥
5. 设置环境变量 `GROQ_API_KEY`

> 免费额度非常充足，推理速度极快（专用 LPU 芯片）

#### 3. DeepSeek 官方

1. 打开 https://platform.deepseek.com/
2. 注册账号
3. 进入 API Keys 页面
4. 创建并复制密钥
5. 设置环境变量 `DEEPSEEK_API_KEY`

> 新用户送 500 万 token 免费额度

#### 4. 智谱 AI（GLM）

1. 打开 https://open.bigmodel.cn/
2. 注册账号
3. 进入 API 密钥页面
4. 创建密钥（格式: `xxx.xxx`）
5. 设置环境变量 `ZHIPU_API_KEY`

> GLM-4 Flash 模型完全免费

#### 5. 通义千问

1. 打开 https://dashscope.console.aliyun.com/
2. 用阿里云账号登录
3. 开通 DashScope 服务
4. 创建 API Key
5. 设置环境变量 `TONGYI_API_KEY`

> 新用户送 100 万 token 免费额度

### 持久化环境变量

**Windows（永久生效）：**
```powershell
# 在 PowerShell 中执行
[System.Environment]::SetEnvironmentVariable('SILICONFLOW_API_KEY', 'sk-xxx', 'User')
[System.Environment]::SetEnvironmentVariable('GROQ_API_KEY', 'gsk_xxx', 'User')
```

**Linux/macOS：**
```bash
# 添加到 ~/.bashrc 或 ~/.zshrc
export SILICONFLOW_API_KEY="sk-xxx"
export GROQ_API_KEY="gsk_xxx"
```

---

## 项目结构

```
codepilot/
├── backend/
│   ├── main.py                # FastAPI 入口
│   ├── config.py              # 多 Provider 配置
│   ├── providers.py           # AI 调用抽象层
│   ├── requirements.txt
│   └── routers/
│       ├── code.py            # 代码处理路由
│       └── chat.py            # 对话 + Provider 列表接口
├── frontend/
│   ├── src/
│   │   ├── App.jsx            # 主应用
│   │   ├── components/
│   │   │   ├── ProviderSelector.jsx  # AI 服务选择器
│   │   │   ├── CodeEditor.jsx       # Monaco 编辑器
│   │   │   ├── ChatPanel.jsx        # 多轮对话
│   │   │   └── ...
│   │   ├── hooks/useApi.js
│   │   └── utils/languages.js
│   └── ...
├── .gitignore
└── README.md
```

---

## API 接口

| 方法 | 路径 | 说明 |
|------|------|------|
| POST | `/api/code/review` | 代码审查 |
| POST | `/api/code/explain` | 代码解释 |
| POST | `/api/code/refactor` | 代码重构 |
| POST | `/api/code/bugfix` | Bug 检测 |
| POST | `/api/code/generate` | 代码生成 |
| POST | `/api/chat/completions` | 多轮对话 |
| GET | `/api/chat/providers` | 获取可用 AI 服务列表 |
| GET | `/api/health` | 健康检查 |

### 请求示例

```json
// POST /api/code/review — 使用 SiliconFlow
{
  "code": "def add(a, b):\n    return a + b",
  "language": "python",
  "provider": "siliconflow",
  "model": "Qwen/Qwen2.5-7B-Instruct"
}

// POST /api/code/generate — 使用 Groq
{
  "prompt": "写一个快速排序",
  "language": "python",
  "provider": "groq",
  "model": "llama-3.1-8b-instant"
}
```

---

## 部署到生产

```bash
cd frontend && npm run build
cd ../backend
uvicorn main:app --host 0.0.0.0 --port 8000
```

访问 `http://localhost:8000` 即可。

---

## 技术栈

| 层 | 技术 | 用途 |
|----|------|------|
| 前端 | React 18 + Vite | UI 框架 + 构建工具 |
| 样式 | Tailwind CSS | 原子化 CSS |
| 编辑器 | Monaco Editor | VS Code 同款代码编辑器 |
| 图标 | Lucide React | 图标库 |
| 后端 | FastAPI | 高性能 Python API 框架 |
| AI | Ollama / SiliconFlow / Groq / DeepSeek / 智谱 / 通义 / OpenAI | 多服务支持 |
| HTTP | httpx | 异步 HTTP 客户端 |

---

## License

MIT

# CodePilot

> AI 智能代码助手 — 全栈 Vibe Coding 项目

一个基于 React + FastAPI + Ollama 的全栈代码助手平台，支持代码审查、解释、重构、Bug检测、代码生成和多轮对话。

![Tech Stack](https://img.shields.io/badge/React-18-blue?logo=react) ![Tech Stack](https://img.shields.io/badge/FastAPI-0.115-green?logo=fastapi) ![Tech Stack](https://img.shields.io/badge/Ollama-Local_AI-purple)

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

### 技术亮点

- Monaco Editor（VS Code 同款编辑器）支持语法高亮
- 支持 14+ 种编程语言
- Markdown 渲染的 AI 输出
- 一键复制结果
- 暗色主题设计
- 完全本地运行，无需 API Key

---

## 快速开始

### 环境要求

- **Node.js** >= 18
- **Python** >= 3.10
- **Ollama** 已安装并运行

### 第一步：安装 Ollama 并拉取模型

```bash
# 安装 Ollama（如已安装跳过）
# Windows: https://ollama.com/download
# macOS: brew install ollama
# Linux: curl -fsSL https://ollama.com/install.sh | sh

# 启动 Ollama 服务
ollama serve

# 拉取模型（选择一个即可）
ollama pull qwen3:8b        # 推荐：8B 参数，效果好
ollama pull deepseek-r1:8b   # 备选：推理能力强
ollama pull codellama:7b     # 备选：代码专用
```

### 第二步：启动后端

```bash
# 进入后端目录
cd backend

# 创建虚拟环境
python -m venv venv

# 激活虚拟环境
# Windows:
venv\Scripts\activate
# macOS/Linux:
source venv/bin/activate

# 安装依赖
pip install -r requirements.txt

# 启动服务
uvicorn main:app --reload --port 8000
```

后端运行在 `http://localhost:8000`

### 第三步：启动前端

```bash
# 进入前端目录（新终端）
cd frontend

# 安装依赖
npm install

# 启动开发服务器
npm run dev
```

前端运行在 `http://localhost:5173`

### 第四步：打开浏览器

访问 `http://localhost:5173`，开始使用！

---

## 项目结构

```
codepilot/
├── backend/                    # 后端
│   ├── main.py                # FastAPI 入口
│   ├── requirements.txt       # Python 依赖
│   └── routers/
│       ├── code.py            # 代码处理路由（审查/解释/重构/检测/生成）
│       └── chat.py            # 多轮对话路由
├── frontend/                   # 前端
│   ├── index.html             # HTML 入口
│   ├── package.json           # Node.js 依赖
│   ├── vite.config.js         # Vite 配置
│   ├── tailwind.config.js     # Tailwind CSS 配置
│   ├── public/
│   │   └── favicon.svg        # 网站图标
│   └── src/
│       ├── main.jsx           # React 入口
│       ├── App.jsx            # 主应用组件
│       ├── index.css          # 全局样式
│       ├── components/
│       │   ├── Header.jsx     # 顶部导航栏
│       │   ├── Sidebar.jsx    # 功能选择面板
│       │   ├── CodeEditor.jsx # Monaco 代码编辑器
│       │   ├── ResultPanel.jsx# AI 输出展示
│       │   ├── PromptInput.jsx# 输入框组件
│       │   └── ChatPanel.jsx  # 多轮对话界面
│       ├── hooks/
│       │   └── useApi.js      # API 调用 Hook
│       └── utils/
│           └── languages.js   # 语言和功能配置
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
| GET | `/api/health` | 健康检查 |

### 请求示例

```json
// POST /api/code/review
{
  "code": "def add(a, b):\n    return a + b",
  "language": "python",
  "extra": ""
}

// POST /api/code/generate
{
  "prompt": "写一个快速排序",
  "language": "python"
}
```

---

## 自定义模型

在 `backend/routers/code.py` 和 `backend/routers/chat.py` 中修改 `DEFAULT_MODEL` 变量：

```python
DEFAULT_MODEL = "qwen3:8b"        # 默认
DEFAULT_MODEL = "deepseek-r1:8b"  # 推理能力强
DEFAULT_MODEL = "codellama:7b"    # 代码专用
DEFAULT_MODEL = "llama3:8b"       # 通用模型
```

---

## 部署到生产

```bash
# 1. 构建前端
cd frontend
npm run build

# 2. 后端会自动挂载 dist 目录
# 启动后端即可同时提供 API 和静态文件

# 启动生产服务器
cd backend
uvicorn main:app --host 0.0.0.0 --port 8000
```

访问 `http://localhost:8000` 即可使用完整应用。

---

## 技术栈

| 层 | 技术 | 用途 |
|----|------|------|
| 前端 | React 18 + Vite | UI 框架 + 构建工具 |
| 样式 | Tailwind CSS | 原子化 CSS |
| 编辑器 | Monaco Editor | VS Code 同款代码编辑器 |
| 图标 | Lucide React | 图标库 |
| 渲染 | React Markdown | Markdown 渲染 |
| 后端 | FastAPI | 高性能 Python API 框架 |
| AI | Ollama | 本地大语言模型运行时 |
| HTTP | httpx | 异步 HTTP 客户端 |

---

## 开发者

用 Cursor / Claude Code / Codex 等 AI 编程工具全程辅助开发。

## License

MIT

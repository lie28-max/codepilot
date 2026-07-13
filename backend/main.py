"""CodePilot - AI 智能代码助手后端"""

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from pathlib import Path

from routers import code, chat

app = FastAPI(title="CodePilot", version="1.0.0", description="AI 驱动的全栈代码助手")

# CORS 配置 — 开发阶段允许所有来源
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# 注册路由
app.include_router(code.router, prefix="/api/code", tags=["代码处理"])
app.include_router(chat.router, prefix="/api/chat", tags=["AI 对话"])

# 生产环境：挂载前端静态文件
dist_path = Path(__file__).parent.parent / "frontend" / "dist"
if dist_path.exists():
    app.mount("/", StaticFiles(directory=str(dist_path), html=True), name="static")


@app.get("/api/health")
async def health():
    return {"status": "ok", "service": "CodePilot"}

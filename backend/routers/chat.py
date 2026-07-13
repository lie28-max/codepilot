"""AI 对话路由 — 多轮对话"""

from fastapi import APIRouter
from pydantic import BaseModel
from typing import List
from providers import chat_completion_multi, list_providers

router = APIRouter()


class Message(BaseModel):
    role: str
    content: str


class ChatRequest(BaseModel):
    messages: List[Message]
    provider: str = "ollama"
    model: str | None = None


@router.post("/completions")
async def chat_completions(req: ChatRequest):
    """多轮对话接口"""
    messages = [{"role": "system", "content": "你是 CodePilot，一个专业的 AI 编程助手。用中文回答，简洁高效。"}]
    messages += [{"role": m.role, "content": m.content} for m in req.messages]

    reply = await chat_completion_multi(req.provider, req.model, messages)
    return {"reply": reply}


@router.get("/providers")
async def get_providers():
    """获取所有可用 provider 列表"""
    return await list_providers()

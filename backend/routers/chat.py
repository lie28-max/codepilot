"""AI 对话路由 — 多轮对话"""

from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from typing import List
import httpx

router = APIRouter()

OLLAMA_URL = "http://localhost:11434/api/chat"
DEFAULT_MODEL = "mimo-v2.5"


class Message(BaseModel):
    role: str  # "user" 或 "assistant"
    content: str


class ChatRequest(BaseModel):
    messages: List[Message]
    model: str = DEFAULT_MODEL


@router.post("/completions")
async def chat_completions(req: ChatRequest):
    """多轮对话接口"""
    messages = [{"role": "system", "content": "你是 CodePilot，一个专业的 AI 编程助手。用中文回答，简洁高效。"}]
    messages += [{"role": m.role, "content": m.content} for m in req.messages]

    payload = {
        "model": req.model,
        "messages": messages,
        "stream": False,
    }

    try:
        async with httpx.AsyncClient(timeout=120.0) as client:
            resp = await client.post(OLLAMA_URL, json=payload)
            resp.raise_for_status()
            reply = resp.json()["message"]["content"]
            return {"reply": reply}
    except httpx.ConnectError:
        raise HTTPException(status_code=503, detail="无法连接 Ollama 服务")
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

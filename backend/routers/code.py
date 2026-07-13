"""代码处理路由 — 审查 / 生成 / 重构 / 解释"""

from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
import httpx

router = APIRouter()

OLLAMA_URL = "http://localhost:11434/api/chat"
DEFAULT_MODEL = "mimo-v2.5"


# ---------- 数据模型 ----------

class CodeRequest(BaseModel):
    code: str
    language: str = "auto"
    extra: str = ""  # 额外上下文（如重构方向）


class GenerateRequest(BaseModel):
    prompt: str
    language: str = "python"
    extra: str = ""


# ---------- 系统提示词 ----------

SYSTEM_PROMPTS = {
    "review": "你是资深代码审查专家。对用户提交的代码进行审查，指出问题、风险和改进建议。用中文回答，按严重程度排序（严重 > 警告 > 建议）。格式清晰。",
    "explain": "你是代码解释专家。用通俗易懂的中文解释用户提交的代码，说明每部分的作用、整体逻辑和关键设计。",
    "refactor": "你是重构专家。对用户提交的代码进行重构，保持功能不变的同时提升可读性、性能和可维护性。输出重构后的完整代码并解释改动原因。",
    "bugfix": "你是 Bug 检测专家。仔细分析用户提交的代码，找出潜在的 Bug、逻辑错误和边界情况。用中文详细说明每个问题。",
    "generate": "你是全栈开发专家。根据用户的描述生成高质量代码。输出完整可运行的代码，使用中文注释。",
}


# ---------- 通用调用函数 ----------

async def call_ollama(system: str, user_msg: str, model: str = DEFAULT_MODEL) -> str:
    """调用 Ollama 本地模型"""
    payload = {
        "model": model,
        "messages": [
            {"role": "system", "content": system},
            {"role": "user", "content": user_msg},
        ],
        "stream": False,
    }
    try:
        async with httpx.AsyncClient(timeout=120.0) as client:
            resp = await client.post(OLLAMA_URL, json=payload)
            resp.raise_for_status()
            return resp.json()["message"]["content"]
    except httpx.ConnectError:
        raise HTTPException(status_code=503, detail="无法连接 Ollama 服务，请确认已启动 (ollama serve)")
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"模型调用失败: {str(e)}")


# ---------- 接口 ----------

@router.post("/review")
async def review_code(req: CodeRequest):
    lang_hint = f"语言: {req.language}" if req.language != "auto" else ""
    user_msg = f"{lang_hint}\n\n```\n{req.code}\n```"
    result = await call_ollama(SYSTEM_PROMPTS["review"], user_msg)
    return {"result": result}


@router.post("/explain")
async def explain_code(req: CodeRequest):
    lang_hint = f"语言: {req.language}" if req.language != "auto" else ""
    user_msg = f"{lang_hint}\n\n```\n{req.code}\n```"
    result = await call_ollama(SYSTEM_PROMPTS["explain"], user_msg)
    return {"result": result}


@router.post("/refactor")
async def refactor_code(req: CodeRequest):
    extra = f"\n额外要求: {req.extra}" if req.extra else ""
    lang_hint = f"语言: {req.language}" if req.language != "auto" else ""
    user_msg = f"{lang_hint}{extra}\n\n```\n{req.code}\n```"
    result = await call_ollama(SYSTEM_PROMPTS["refactor"], user_msg)
    return {"result": result}


@router.post("/bugfix")
async def bugfix_code(req: CodeRequest):
    lang_hint = f"语言: {req.language}" if req.language != "auto" else ""
    user_msg = f"{lang_hint}\n\n```\n{req.code}\n```"
    result = await call_ollama(SYSTEM_PROMPTS["bugfix"], user_msg)
    return {"result": result}


@router.post("/generate")
async def generate_code(req: GenerateRequest):
    extra = f"\n额外要求: {req.extra}" if req.extra else ""
    user_msg = f"目标语言: {req.language}{extra}\n\n需求: {req.prompt}"
    result = await call_ollama(SYSTEM_PROMPTS["generate"], user_msg)
    return {"result": result}

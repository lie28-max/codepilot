\"\"\"代码处理路由 — 审查 / 生成 / 重构 / 解释 / Bug检测\"\"\"

from fastapi import APIRouter
from pydantic import BaseModel
from providers import chat_completion

router = APIRouter()


# ---------- 数据模型 ----------

class CodeRequest(BaseModel):
    code: str
    language: str = \"auto\"
    extra: str = \"\"
    provider: str = \"ollama\"
    model: str | None = None


class GenerateRequest(BaseModel):
    prompt: str
    language: str = \"python\"
    extra: str = \"\"
    provider: str = \"ollama\"
    model: str | None = None


# ---------- 系统提示词 ----------

SYSTEM_PROMPTS = {
    \"review\": \"你是资深代码审查专家。对用户提交的代码进行审查，指出问题、风险和改进建议。用中文回答，按严重程度排序（严重 > 警告 > 建议）。格式清晰。\",
    \"explain\": \"你是代码解释专家。用通俗易懂的中文解释用户提交的代码，说明每部分的作用、整体逻辑和关键设计。\",
    \"refactor\": \"你是重构专家。对用户提交的代码进行重构，保持功能不变的同时提升可读性、性能和可维护性。输出重构后的完整代码并解释改动原因。\",
    \"bugfix\": \"你是 Bug 检测专家。仔细分析用户提交的代码，找出潜在的 Bug、逻辑错误和边界情况。用中文详细说明每个问题。\",
    \"generate\": \"你是全栈开发专家。根据用户的描述生成高质量代码。输出完整可运行的代码，使用中文注释。\",
}


# ---------- 接口 ----------

@router.post(\"/review\")
async def review_code(req: CodeRequest):
    lang_hint = f\"语言: {req.language}\" if req.language != \"auto\" else \"\"
    user_msg = f\"{lang_hint}\\n\\n```\\n{req.code}\\n```\"
    result = await chat_completion(req.provider, req.model, SYSTEM_PROMPTS[\"review\"], user_msg)
    return {\"result\": result}


@router.post(\"/explain\")
async def explain_code(req: CodeRequest):
    lang_hint = f\"语言: {req.language}\" if req.language != \"auto\" else \"\"
    user_msg = f\"{lang_hint}\\n\\n```\\n{req.code}\\n```\"
    result = await chat_completion(req.provider, req.model, SYSTEM_PROMPTS[\"explain\"], user_msg)
    return {\"result\": result}


@router.post(\"/refactor\")
async def refactor_code(req: CodeRequest):
    extra = f\"\\n额外要求: {req.extra}\" if req.extra else \"\"
    lang_hint = f\"语言: {req.language}\" if req.language != \"auto\" else \"\"
    user_msg = f\"{lang_hint}{extra}\\n\\n```\\n{req.code}\\n```\"
    result = await chat_completion(req.provider, req.model, SYSTEM_PROMPTS[\"refactor\"], user_msg)
    return {\"result\": result}


@router.post(\"/bugfix\")
async def bugfix_code(req: CodeRequest):
    lang_hint = f\"语言: {req.language}\" if req.language != \"auto\" else \"\"
    user_msg = f\"{lang_hint}\\n\\n```\\n{req.code}\\n```\"
    result = await chat_completion(req.provider, req.model, SYSTEM_PROMPTS[\"bugfix\"], user_msg)
    return {\"result\": result}


@router.post(\"/generate\")
async def generate_code(req: GenerateRequest):
    extra = f\"\\n额外要求: {req.extra}\" if req.extra else \"\"
    user_msg = f\"目标语言: {req.language}{extra}\\n\\n需求: {req.prompt}\"
    result = await chat_completion(req.provider, req.model, SYSTEM_PROMPTS[\"generate\"], user_msg)
    return {\"result\": result}

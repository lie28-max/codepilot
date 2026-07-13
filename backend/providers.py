\"\"\"AI Provider 抽象层 — 统一调用 Ollama 原生 / OpenAI 兼容 API\"\"\"

import httpx
from fastapi import HTTPException
from config import get_provider, get_api_key

# 默认使用 Ollama 本地
DEFAULT_PROVIDER = \"ollama\"


async def chat_completion(
    provider_name: str,
    model: str | None,
    system: str,
    user_msg: str,
    temperature: float = 0.7,
) -> str:
    \"\"\"
    统一调用入口。
    - Ollama: 使用原生 /api/chat 格式
    - 其他: 使用 OpenAI 兼容 /v1/chat/completions 格式
    \"\"\"
    provider = get_provider(provider_name)
    use_openai = provider.get(\"use_openai_format\", False)

    # 确定模型
    if not model:
        model = provider.get(\"default_model\", \"\")

    # 获取 API Key（如有）
    api_key = get_api_key(provider_name)
    if provider.get(\"api_key_env\") and not api_key:
        raise HTTPException(
            status_code=400,
            detail=f\"请设置环境变量 {provider['api_key_env']} 以使用 {provider['name']}\"
        )

    messages = [
        {\"role\": \"system\", \"content\": system},
        {\"role\": \"user\", \"content\": user_msg},
    ]

    try:
        if use_openai:
            return await _call_openai_format(provider, model, messages, api_key, temperature)
        else:
            return await _call_ollama_format(provider, model, messages)
    except httpx.ConnectError:
        raise HTTPException(
            status_code=503,
            detail=f\"无法连接 {provider['name']} 服务 ({provider['base_url']})\"
        )
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f\"{provider['name']} 调用失败: {str(e)}\")


async def chat_completion_multi(
    provider_name: str,
    model: str | None,
    messages: list[dict],
    temperature: float = 0.7,
) -> str:
    \"\"\"多轮对话调用\"\"\"
    provider = get_provider(provider_name)
    use_openai = provider.get(\"use_openai_format\", False)

    if not model:
        model = provider.get(\"default_model\", \"\")

    api_key = get_api_key(provider_name)
    if provider.get(\"api_key_env\") and not api_key:
        raise HTTPException(
            status_code=400,
            detail=f\"请设置环境变量 {provider['api_key_env']} 以使用 {provider['name']}\"
        )

    try:
        if use_openai:
            return await _call_openai_format(provider, model, messages, api_key, temperature)
        else:
            return await _call_ollama_format(provider, model, messages)
    except httpx.ConnectError:
        raise HTTPException(
            status_code=503,
            detail=f\"无法连接 {provider['name']} 服务\"
        )
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f\"调用失败: {str(e)}\")


# ---------- 内部调用函数 ----------

async def _call_ollama_format(provider: dict, model: str, messages: list[dict]) -> str:
    \"\"\"Ollama 原生格式调用\"\"\"
    url = provider[\"base_url\"] + provider[\"chat_endpoint\"]
    payload = {
        \"model\": model,
        \"messages\": messages,
        \"stream\": False,
    }
    async with httpx.AsyncClient(timeout=120.0) as client:
        resp = await client.post(url, json=payload)
        resp.raise_for_status()
        return resp.json()[\"message\"][\"content\"]


async def _call_openai_format(
    provider: dict,
    model: str,
    messages: list[dict],
    api_key: str | None,
    temperature: float,
) -> str:
    \"\"\"OpenAI 兼容格式调用\"\"\"
    url = provider[\"base_url\"] + provider[\"chat_endpoint\"]
    payload = {
        \"model\": model,
        \"messages\": messages,
        \"temperature\": temperature,
        \"stream\": False,
    }
    headers = {\"Content-Type\": \"application/json\"}
    if api_key:
        headers[\"Authorization\"] = f\"Bearer {api_key}\"

    async with httpx.AsyncClient(timeout=120.0) as client:
        resp = await client.post(url, json=payload, headers=headers)
        resp.raise_for_status()
        data = resp.json()
        return data[\"choices\"][0][\"message\"][\"content\"]


# ---------- Provider 管理接口 ----------

async def list_providers() -> list[dict]:
    \"\"\"列出所有可用 provider（脱敏）\"\"\"
    from config import PROVIDERS
    result = []
    for key, p in PROVIDERS.items():
        api_key = get_api_key(key)
        has_key = bool(api_key) if p.get(\"api_key_env\") else True
        result.append({
            \"id\": key,
            \"name\": p[\"name\"],
            \"models\": p[\"models\"],
            \"default_model\": p[\"default_model\"],
            \"has_api_key\": has_key,
            \"register_url\": p.get(\"register_url\", \"\"),
            \"note\": p.get(\"note\", \"\"),
        })
    return result

\"\"\"多 Provider 配置 — 支持 Ollama 本地 + 公益 API\"\"\"

import os

# ============================================================
#  Provider 定义
#  每个 provider 包含: name, base_url, models, api_key_env
#  api_key_env = None 表示无需 API Key（如 Ollama）
# ============================================================

PROVIDERS = {
    # ---------- 本地模型 ----------
    \"ollama\": {
        \"name\": \"Ollama（本地）\",
        \"base_url\": \"http://localhost:11434\",
        \"chat_endpoint\": \"/api/chat\",        # Ollama 原生格式
        \"openai_endpoint\": \"/v1/chat/completions\",  # Ollama 也支持 OpenAI 格式
        \"use_openai_format\": False,            # 默认用 Ollama 原生格式
        \"api_key_env\": None,
        \"models\": [
            {\"id\": \"qwen3:8b\", \"label\": \"Qwen3 8B\"},
            {\"id\": \"deepseek-r1:8b\", \"label\": \"DeepSeek-R1 8B\"},
            {\"id\": \"codellama:7b\", \"label\": \"CodeLlama 7B\"},
            {\"id\": \"llama3:8b\", \"label\": \"Llama3 8B\"},
            {\"id\": \"mimo-v2.5\", \"label\": \"MiMo v2.5\"},
        ],
        \"default_model\": \"qwen3:8b\",
    },

    # ---------- SiliconFlow 硅基流动（免费额度）----------
    \"siliconflow\": {
        \"name\": \"SiliconFlow 硅基流动\",
        \"base_url\": \"https://api.siliconflow.cn/v1\",
        \"chat_endpoint\": \"/chat/completions\",
        \"use_openai_format\": True,
        \"api_key_env\": \"SILICONFLOW_API_KEY\",
        \"models\": [
            {\"id\": \"Qwen/Qwen2.5-7B-Instruct\", \"label\": \"Qwen2.5 7B（免费）\"},
            {\"id\": \"Qwen/Qwen2.5-14B-Instruct\", \"label\": \"Qwen2.5 14B\"},
            {\"id\": \"deepseek-ai/DeepSeek-V3\", \"label\": \"DeepSeek V3\"},
            {\"id\": \"deepseek-ai/DeepSeek-R1\", \"label\": \"DeepSeek R1\"},
            {\"id\": \"THUDM/glm-4-9b-chat\", \"label\": \"GLM-4 9B（免费）\"},
            {\"id\": \"meta-llama/Meta-Llama-3.1-8B-Instruct\", \"label\": \"Llama 3.1 8B（免费）\"},
        ],
        \"default_model\": \"Qwen/Qwen2.5-7B-Instruct\",
        \"register_url\": \"https://cloud.siliconflow.cn/\",
        \"note\": \"注册即送 14 元额度，部分模型永久免费\",
    },

    # ---------- Groq（免费，速度极快）----------
    \"groq\": {
        \"name\": \"Groq（免费极速）\",
        \"base_url\": \"https://api.groq.com/openai/v1\",
        \"chat_endpoint\": \"/chat/completions\",
        \"use_openai_format\": True,
        \"api_key_env\": \"GROQ_API_KEY\",
        \"models\": [
            {\"id\": \"llama-3.1-8b-instant\", \"label\": \"Llama 3.1 8B（免费）\"},
            {\"id\": \"llama-3.3-70b-versatile\", \"label\": \"Llama 3.3 70B（免费）\"},
            {\"id\": \"gemma2-9b-it\", \"label\": \"Gemma2 9B（免费）\"},
        ],
        \"default_model\": \"llama-3.1-8b-instant\",
        \"register_url\": \"https://console.groq.com/\",
        \"note\": \"免费额度充足，推理速度最快（LPU 芯片）\",
    },

    # ---------- DeepSeek 官方 ----------
    \"deepseek\": {
        \"name\": \"DeepSeek 官方\",
        \"base_url\": \"https://api.deepseek.com/v1\",
        \"chat_endpoint\": \"/chat/completions\",
        \"use_openai_format\": True,
        \"api_key_env\": \"DEEPSEEK_API_KEY\",
        \"models\": [
            {\"id\": \"deepseek-chat\", \"label\": \"DeepSeek V3\"},
            {\"id\": \"deepseek-reasoner\", \"label\": \"DeepSeek R1\"},
        ],
        \"default_model\": \"deepseek-chat\",
        \"register_url\": \"https://platform.deepseek.com/\",
        \"note\": \"新用户送 500 万 token 免费额度\",
    },

    # ---------- 智谱 GLM ----------
    \"zhipu\": {
        \"name\": \"智谱 AI（GLM）\",
        \"base_url\": \"https://open.bigmodel.cn/api/paas/v4\",
        \"chat_endpoint\": \"/chat/completions\",
        \"use_openai_format\": True,
        \"api_key_env\": \"ZHIPU_API_KEY\",
        \"models\": [
            {\"id\": \"glm-4-flash\", \"label\": \"GLM-4 Flash（免费）\"},
            {\"id\": \"glm-4-air\", \"label\": \"GLM-4 Air\"},
            {\"id\": \"glm-4\", \"label\": \"GLM-4\"},
        ],
        \"default_model\": \"glm-4-flash\",
        \"register_url\": \"https://open.bigmodel.cn/\",
        \"note\": \"GLM-4 Flash 模型免费\",
    },

    # ---------- 通义千问 ----------
    \"tongyi\": {
        \"name\": \"通义千问\",
        \"base_url\": \"https://dashscope.aliyuncs.com/compatible-mode/v1\",
        \"chat_endpoint\": \"/chat/completions\",
        \"use_openai_format\": True,
        \"api_key_env\": \"TONGYI_API_KEY\",
        \"models\": [
            {\"id\": \"qwen-turbo\", \"label\": \"Qwen Turbo（免费额度）\"},
            {\"id\": \"qwen-plus\", \"label\": \"Qwen Plus\"},
            {\"id\": \"qwen-max\", \"label\": \"Qwen Max\"},
        ],
        \"default_model\": \"qwen-turbo\",
        \"register_url\": \"https://dashscope.console.aliyun.com/\",
        \"note\": \"新用户送 100 万 token 免费额度\",
    },

    # ---------- OpenAI（付费，兼容格式通用）----------
    \"openai\": {
        \"name\": \"OpenAI\",
        \"base_url\": \"https://api.openai.com/v1\",
        \"chat_endpoint\": \"/chat/completions\",
        \"use_openai_format\": True,
        \"api_key_env\": \"OPENAI_API_KEY\",
        \"models\": [
            {\"id\": \"gpt-4o-mini\", \"label\": \"GPT-4o Mini\"},
            {\"id\": \"gpt-4o\", \"label\": \"GPT-4o\"},
        ],
        \"default_model\": \"gpt-4o-mini\",
        \"register_url\": \"https://platform.openai.com/\",
        \"note\": \"付费使用\",
    },

    # ---------- 自定义 OpenAI 兼容 ----------
    \"custom\": {
        \"name\": \"自定义 API（OpenAI 兼容）\",
        \"base_url\": \"\",
        \"chat_endpoint\": \"/chat/completions\",
        \"use_openai_format\": True,
        \"api_key_env\": \"CUSTOM_API_KEY\",
        \"models\": [],
        \"default_model\": \"\",
        \"note\": \"填写自定义 base_url 和 API Key\",
    },
}


def get_provider(name: str) -> dict:
    \"\"\"获取 provider 配置\"\"\"
    return PROVIDERS.get(name, PROVIDERS[\"ollama\"])

\ndef get_api_key(provider_name: str) -> str | None:
    \"\"\"从环境变量获取 API Key\"\"\"
    provider = get_provider(provider_name)
    env_key = provider.get(\"api_key_env\")
    if not env_key:
        return None
    return os.environ.get(env_key)

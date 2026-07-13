import { useState, useEffect } from 'react'
import { ChevronDown, ExternalLink, Key, Check } from 'lucide-react'

export default function ProviderSelector({ provider, model, onProviderChange, onModelChange }) {
  const [providers, setProviders] = useState([])
  const [expanded, setExpanded] = useState(false)

  useEffect(() => {
    fetch('/api/chat/providers')
      .then(r => r.json())
      .then(setProviders)
      .catch(() => {
        // 回退到静态配置
        setProviders(FALLBACK_PROVIDERS)
      })
  }, [])

  const current = providers.find(p => p.id === provider) || providers[0]
  const models = current?.models || []

  return (
    <div className="relative">
      {/* 当前选中显示 */}
      <button
        onClick={() => setExpanded(!expanded)}
        className="flex items-center gap-2 px-3 py-1.5 bg-gray-800 border border-gray-700 rounded-lg text-sm hover:border-gray-600 transition-colors"
      >
        <span className="text-gray-300">{current?.name || 'Ollama'}</span>
        <ChevronDown size={14} className={`text-gray-500 transition-transform ${expanded ? 'rotate-180' : ''}`} />
      </button>

      {/* 下拉面板 */}
      {expanded && (
        <>
          <div className="fixed inset-0 z-40" onClick={() => setExpanded(false)} />
          <div className="absolute top-full left-0 mt-2 w-80 bg-gray-800 border border-gray-700 rounded-xl shadow-2xl z-50 p-3">
            {/* Provider 列表 */}
            <div className="text-xs font-semibold text-gray-500 mb-2">选择 AI 服务</div>
            <div className="space-y-1 mb-3">
              {providers.map(p => (
                <button
                  key={p.id}
                  onClick={() => {
                    onProviderChange(p.id)
                    onModelChange(p.default_model)
                  }}
                  className={`w-full flex items-center justify-between px-3 py-2 rounded-lg text-left transition-colors ${
                    provider === p.id
                      ? 'bg-indigo-500/15 text-indigo-400'
                      : 'text-gray-300 hover:bg-gray-700/50'
                  }`}
                >
                  <div className="flex items-center gap-2">
                    {provider === p.id && <Check size={14} />}
                    <span className="text-sm">{p.name}</span>
                  </div>
                  <div className="flex items-center gap-2">
                    {p.has_api_key ? (
                      <Key size={10} className="text-green-400" />
                    ) : p.id !== 'ollama' ? (
                      <Key size={10} className="text-red-400" />
                    ) : null}
                    {p.register_url && (
                      <a
                        href={p.register_url}
                        target="_blank"
                        rel="noopener"
                        onClick={e => e.stopPropagation()}
                        className="text-gray-500 hover:text-gray-300"
                      >
                        <ExternalLink size={10} />
                      </a>
                    )}
                  </div>
                </button>
              ))}
            </div>

            {/* Model 列表 */}
            {models.length > 0 && (
              <>
                <div className="border-t border-gray-700 pt-2">
                  <div className="text-xs font-semibold text-gray-500 mb-2">选择模型</div>
                  <div className="space-y-1">
                    {models.map(m => (
                      <button
                        key={m.id}
                        onClick={() => {
                          onModelChange(m.id)
                          setExpanded(false)
                        }}
                        className={`w-full text-left px-3 py-1.5 rounded-lg text-sm transition-colors ${
                          model === m.id
                            ? 'bg-indigo-500/15 text-indigo-400'
                            : 'text-gray-400 hover:bg-gray-700/50 hover:text-gray-200'
                        }`}
                      >
                        {m.label}
                      </button>
                    ))}
                  </div>
                </div>
              </>
            )}

            {/* 提示信息 */}
            {current?.note && (
              <div className="mt-2 px-3 py-2 bg-gray-900/50 rounded-lg">
                <p className="text-xs text-gray-500">{current.note}</p>
              </div>
            )}
          </div>
        </>
      )}
    </div>
  )
}

const FALLBACK_PROVIDERS = [
  { id: 'ollama', name: 'Ollama（本地）', models: [
    { id: 'qwen3:8b', label: 'Qwen3 8B' },
    { id: 'deepseek-r1:8b', label: 'DeepSeek-R1 8B' },
  ], default_model: 'qwen3:8b', has_api_key: true, note: '本地运行，无需 API Key' },
  { id: 'siliconflow', name: 'SiliconFlow 硅基流动', models: [
    { id: 'Qwen/Qwen2.5-7B-Instruct', label: 'Qwen2.5 7B（免费）' },
  ], default_model: 'Qwen/Qwen2.5-7B-Instruct', has_api_key: false, register_url: 'https://cloud.siliconflow.cn/', note: '注册即送额度' },
  { id: 'groq', name: 'Groq（免费极速）', models: [
    { id: 'llama-3.1-8b-instant', label: 'Llama 3.1 8B（免费）' },
  ], default_model: 'llama-3.1-8b-instant', has_api_key: false, register_url: 'https://console.groq.com/', note: '免费额度充足' },
  { id: 'deepseek', name: 'DeepSeek 官方', models: [
    { id: 'deepseek-chat', label: 'DeepSeek V3' },
  ], default_model: 'deepseek-chat', has_api_key: false, register_url: 'https://platform.deepseek.com/', note: '新用户送 500 万 token' },
  { id: 'zhipu', name: '智谱 AI（GLM）', models: [
    { id: 'glm-4-flash', label: 'GLM-4 Flash（免费）' },
  ], default_model: 'glm-4-flash', has_api_key: false, register_url: 'https://open.bigmodel.cn/', note: 'GLM-4 Flash 免费' },
  { id: 'tongyi', name: '通义千问', models: [
    { id: 'qwen-turbo', label: 'Qwen Turbo（免费额度）' },
  ], default_model: 'qwen-turbo', has_api_key: false, register_url: 'https://dashscope.console.aliyun.com/', note: '新用户送 100 万 token' },
]

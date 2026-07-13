import { useState } from 'react'
import Header from './components/Header'
import Sidebar from './components/Sidebar'
import CodeEditor from './components/CodeEditor'
import ResultPanel from './components/ResultPanel'
import ChatPanel from './components/ChatPanel'
import PromptInput from './components/PromptInput'
import ProviderSelector from './components/ProviderSelector'
import { FEATURES } from './utils/languages'
import { useApi } from './hooks/useApi'

export default function App() {
  const [activeFeature, setActiveFeature] = useState('review')
  const [code, setCode] = useState(DEFAULT_CODE)
  const [language, setLanguage] = useState('python')
  const [result, setResult] = useState('')
  const [history, setHistory] = useState([])
  const [provider, setProvider] = useState('ollama')
  const [model, setModel] = useState('')
  const { callApi, loading, error } = useApi()

  const feature = FEATURES.find(f => f.id === activeFeature)
  const isChat = activeFeature === 'chat'
  const isGenerate = activeFeature === 'generate'

  const handleSubmit = async (extra = '') => {
    if (isChat) return
    if (!code.trim() && feature.needsCode) {
      setResult('请先在左侧编辑器中输入代码')
      return
    }
    if (!extra.trim() && feature.needsPrompt) {
      setResult('请先输入需求描述')
      return
    }

    const body = feature.needsCode
      ? { code, language, extra, provider, model: model || undefined }
      : { prompt: extra, language, extra: code, provider, model: model || undefined }

    const res = await callApi(feature.endpoint, body)
    if (res) {
      const output = res.result || res.reply || ''
      setResult(output)
      setHistory(prev => [
        { feature: feature.id, code: code.slice(0, 200), result: output.slice(0, 200), time: new Date(), provider },
        ...prev.slice(0, 19),
      ])
    }
  }

  return (
    <div className="h-screen flex flex-col">
      <Header history={history} />
      <div className="flex flex-1 overflow-hidden">
        <Sidebar active={activeFeature} onChange={setActiveFeature} />
        <main className="flex-1 flex flex-col overflow-hidden">
          {/* Provider 选择栏 */}
          <div className="flex items-center justify-between px-4 py-2 border-b border-gray-800 bg-gray-900/30">
            <ProviderSelector
              provider={provider}
              model={model}
              onProviderChange={setProvider}
              onModelChange={setModel}
            />
            <span className="text-xs text-gray-600">
              {provider === 'ollama' ? '本地推理' : '云端 API'}
            </span>
          </div>

          {isChat ? (
            <ChatPanel provider={provider} model={model} />
          ) : (
            <>
              {feature.needsCode && (
                <div className="flex-1 overflow-hidden border-b border-gray-800">
                  <CodeEditor
                    code={code}
                    onChange={setCode}
                    language={language}
                    onLangChange={setLanguage}
                  />
                </div>
              )}
              {isGenerate && !feature.needsCode && (
                <div className="border-b border-gray-800">
                  <PromptInput
                    placeholder="描述你需要的功能..."
                    onSubmit={handleSubmit}
                    loading={loading}
                  />
                </div>
              )}
              {feature.needsCode && (
                <div className="border-b border-gray-800">
                  <PromptInput
                    placeholder="可选：补充额外要求（如重构方向、特殊约束）..."
                    onSubmit={handleSubmit}
                    loading={loading}
                    optional
                  />
                </div>
              )}
              <ResultPanel result={result} loading={loading} error={error} />
            </>
          )}
        </main>
      </div>
    </div>
  )
}

const DEFAULT_CODE = `# 欢迎使用 CodePilot!
# 在这里粘贴你的代码，然后选择左侧的功能

def fibonacci(n):
    """计算斐波那契数列"""
    if n <= 1:
        return n
    return fibonacci(n-1) + fibonacci(n-2)

# 测试
for i in range(10):
    print(f"F({i}) = {fibonacci(i)}")
`

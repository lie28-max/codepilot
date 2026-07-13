import ReactMarkdown from 'react-markdown'
import { Loader2, AlertCircle, Clipboard, Check } from 'lucide-react'
import { useState } from 'react'

export default function ResultPanel({ result, loading, error }) {
  const [copied, setCopied] = useState(false)

  const handleCopy = () => {
    navigator.clipboard.writeText(result)
    setCopied(true)
    setTimeout(() => setCopied(false), 2000)
  }

  return (
    <div className="flex-1 flex flex-col overflow-hidden">
      <div className="flex items-center justify-between px-3 py-2 border-b border-gray-800 bg-gray-900/30">
        <span className="text-xs font-medium text-gray-400">AI 输出</span>
        {result && (
          <button
            onClick={handleCopy}
            className="flex items-center gap-1 text-xs text-gray-500 hover:text-gray-300 transition-colors"
          >
            {copied ? <Check size={12} /> : <Clipboard size={12} />}
            {copied ? '已复制' : '复制'}
          </button>
        )}
      </div>
      <div className="flex-1 overflow-y-auto p-4">
        {loading && (
          <div className="flex items-center gap-3 text-gray-400">
            <Loader2 size={20} className="animate-spin text-indigo-400" />
            <span className="text-sm">AI 正在分析中...</span>
          </div>
        )}
        {error && (
          <div className="flex items-start gap-3 text-red-400 bg-red-500/10 rounded-lg p-3">
            <AlertCircle size={18} className="mt-0.5 shrink-0" />
            <span className="text-sm">{error}</span>
          </div>
        )}
        {!loading && !error && result && (
          <div className="markdown-body text-sm text-gray-200 leading-relaxed">
            <ReactMarkdown>{result}</ReactMarkdown>
          </div>
        )}
        {!loading && !error && !result && (
          <div className="text-center text-gray-600 text-sm mt-12">
            在左侧输入代码，点击执行按钮开始分析
          </div>
        )}
      </div>
    </div>
  )
}

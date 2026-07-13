import { Code2, Zap, Globe, Server } from 'lucide-react'

export default function Header({ history }) {
  return (
    <header className="h-14 border-b border-gray-800 bg-gray-900/80 backdrop-blur-sm flex items-center justify-between px-4 shrink-0">
      <div className="flex items-center gap-3">
        <div className="w-8 h-8 rounded-lg bg-gradient-to-br from-indigo-500 to-purple-600 flex items-center justify-center">
          <Code2 size={18} className="text-white" />
        </div>
        <h1 className="text-lg font-bold bg-gradient-to-r from-indigo-400 to-purple-400 bg-clip-text text-transparent">
          CodePilot
        </h1>
        <span className="text-xs text-gray-500 hidden sm:block">AI 智能代码助手</span>
      </div>
      <div className="flex items-center gap-4">
        <div className="flex items-center gap-1.5 text-xs text-gray-500">
          <Zap size={12} className="text-green-400" />
          <span>支持 7 个 AI 服务</span>
        </div>
        <div className="flex items-center gap-1.5 text-xs text-gray-500">
          <Globe size={12} className="text-blue-400" />
          <span className="hidden md:block">Ollama / SiliconFlow / Groq / DeepSeek / 智谱 / 通义 / OpenAI</span>
        </div>
        {history.length > 0 && (
          <span className="text-xs text-gray-600">
            已处理 {history.length} 个任务
          </span>
        )}
      </div>
    </header>
  )
}

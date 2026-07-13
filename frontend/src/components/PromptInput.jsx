import { useState } from 'react'
import { Send, Loader2 } from 'lucide-react'

export default function PromptInput({ placeholder, onSubmit, loading, optional = false }) {
  const [value, setValue] = useState('')

  const handleSubmit = () => {
    if (loading) return
    onSubmit(value)
    if (!optional) setValue('')
  }

  const handleKeyDown = (e) => {
    if (e.key === 'Enter' && !e.shiftKey) {
      e.preventDefault()
      handleSubmit()
    }
  }

  return (
    <div className="flex items-center gap-2 px-3 py-2 bg-gray-900/30">
      <input
        type="text"
        value={value}
        onChange={e => setValue(e.target.value)}
        onKeyDown={handleKeyDown}
        placeholder={placeholder}
        className="flex-1 bg-gray-800/50 text-sm text-gray-200 border border-gray-700 rounded-lg px-3 py-2 focus:outline-none focus:ring-1 focus:ring-indigo-500 placeholder-gray-500"
      />
      <button
        onClick={handleSubmit}
        disabled={loading}
        className="flex items-center gap-1.5 px-4 py-2 bg-indigo-600 hover:bg-indigo-500 disabled:bg-gray-700 text-white text-sm font-medium rounded-lg transition-colors"
      >
        {loading ? (
          <Loader2 size={14} className="animate-spin" />
        ) : (
          <Send size={14} />
        )}
        {optional ? '附加执行' : '执行'}
      </button>
    </div>
  )
}

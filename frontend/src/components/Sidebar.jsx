import { FEATURES } from '../utils/languages'
import {
  Search,
  Code,
  Wrench,
  Bug,
  Sparkles,
  MessageCircle,
} from 'lucide-react'

const ICONS = {
  review: Search,
  explain: Code,
  refactor: Wrench,
  bugfix: Bug,
  generate: Sparkles,
  chat: MessageCircle,
}

export default function Sidebar({ active, onChange }) {
  return (
    <aside className="w-56 border-r border-gray-800 bg-gray-900/50 p-3 flex flex-col gap-1 shrink-0 overflow-y-auto">
      <div className="text-xs font-semibold text-gray-500 uppercase tracking-wider px-2 py-2">
        功能面板
      </div>
      {FEATURES.map(f => {
        const Icon = ICONS[f.id] || Code
        const isActive = active === f.id
        return (
          <button
            key={f.id}
            onClick={() => onChange(f.id)}
            className={`flex items-start gap-3 w-full px-3 py-2.5 rounded-lg text-left transition-all ${
              isActive
                ? 'bg-indigo-500/15 text-indigo-400 ring-1 ring-indigo-500/30'
                : 'text-gray-400 hover:bg-gray-800/50 hover:text-gray-200'
            }`}
          >
            <Icon size={18} className={`mt-0.5 shrink-0 ${isActive ? 'text-indigo-400' : ''}`} />
            <div>
              <div className="text-sm font-medium">{f.label}</div>
              <div className="text-xs text-gray-500 mt-0.5 leading-snug">
                {f.description}
              </div>
            </div>
          </button>
        )
      })}
    </aside>
  )
}

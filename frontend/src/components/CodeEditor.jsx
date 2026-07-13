import Editor from '@monaco-editor/react'
import { LANGUAGES } from '../utils/languages'

export default function CodeEditor({ code, onChange, language, onLangChange }) {
  return (
    <div className="h-full flex flex-col">
      <div className="flex items-center justify-between px-3 py-2 border-b border-gray-800 bg-gray-900/30">
        <span className="text-xs font-medium text-gray-400">编辑器</span>
        <select
          value={language}
          onChange={e => onLangChange(e.target.value)}
          className="text-xs bg-gray-800 text-gray-300 border border-gray-700 rounded px-2 py-1 focus:outline-none focus:ring-1 focus:ring-indigo-500"
        >
          {LANGUAGES.map(l => (
            <option key={l.id} value={l.id}>{l.label}</option>
          ))}
        </select>
      </div>
      <div className="flex-1 editor-container">
        <Editor
          height="100%"
          language={LANGUAGES.find(l => l.id === language)?.monacoId || 'plaintext'}
          value={code}
          onChange={val => onChange(val || '')}
          theme="vs-dark"
          options={{
            fontSize: 14,
            fontFamily: "'Cascadia Code', 'Fira Code', monospace",
            minimap: { enabled: false },
            scrollBeyondLastLine: false,
            wordWrap: 'on',
            automaticLayout: true,
            tabSize: 2,
            padding: { top: 12 },
          }}
        />
      </div>
    </div>
  )
}

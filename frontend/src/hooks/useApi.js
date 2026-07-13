import { useState, useCallback } from 'react'

const BASE = '' // 由 Vite proxy 转发

/**
 * 通用 API 调用 Hook
 */
export function useApi() {
  const [loading, setLoading] = useState(false)
  const [error, setError] = useState(null)

  const callApi = useCallback(async (endpoint, body) => {
    setLoading(true)
    setError(null)
    try {
      const resp = await fetch(`${BASE}${endpoint}`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify(body),
      })
      if (!resp.ok) {
        const err = await resp.json().catch(() => ({ detail: resp.statusText }))
        throw new Error(err.detail || '请求失败')
      }
      return await resp.json()
    } catch (e) {
      setError(e.message)
      return null
    } finally {
      setLoading(false)
    }
  }, [])

  return { callApi, loading, error, setError }
}

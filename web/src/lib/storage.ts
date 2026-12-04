import type { ThemeMode } from '../types'

// client-localstorage-schema & js-cache-storage:
// Versioned key, minimal payload, try/catch for private browsing, and in-memory cache.
const STORAGE_KEY = 'cf-pages-prefs:v1'

interface PrefsSchema {
  theme: ThemeMode
}

let memoryCache: PrefsSchema | null = null

export function getInitialTheme(): ThemeMode {
  if (typeof document !== 'undefined') {
    const attr = document.documentElement.getAttribute('data-theme')
    if (attr === 'dark' || attr === 'light') {
      return attr
    }
  }
  if (memoryCache) return memoryCache.theme
  try {
    const raw = localStorage.getItem(STORAGE_KEY)
    if (raw) {
      const parsed = JSON.parse(raw) as Partial<PrefsSchema>
      if (parsed.theme === 'dark' || parsed.theme === 'light') {
        memoryCache = { theme: parsed.theme }
        return parsed.theme
      }
    }
  } catch {
    // Ignore storage access failures in private/restricted browsers
  }
  if (typeof window !== 'undefined' && window.matchMedia('(prefers-color-scheme: dark)').matches) {
    return 'dark'
  }
  return 'light'
}

export function applyAndSaveTheme(theme: ThemeMode): void {
  memoryCache = { theme }
  if (typeof document !== 'undefined') {
    document.documentElement.setAttribute('data-theme', theme)
  }
  try {
    localStorage.setItem(STORAGE_KEY, JSON.stringify({ theme }))
  } catch {
    // Ignore quota or privacy errors
  }
}

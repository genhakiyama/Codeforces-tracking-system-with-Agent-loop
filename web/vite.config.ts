import { defineConfig } from 'vite'
import react from '@vitejs/plugin-react'

function resolveBase(): string {
  const raw = process.env.VITE_BASE_PATH?.trim()
  if (!raw) return './'
  const withLeading = raw.startsWith('/') ? raw : `/${raw}`
  return withLeading.endsWith('/') ? withLeading : `${withLeading}/`
}

export default defineConfig({
  base: resolveBase(),
  plugins: [react()],
  build: {
    outDir: '../_site',
    emptyOutDir: true,
    rollupOptions: {
      output: {
        manualChunks: {
          'markdown-engine': ['marked', 'highlight.js/lib/core'],
        },
      },
    },
  },
})

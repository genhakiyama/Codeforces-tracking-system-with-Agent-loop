import type { ContentManifest, DocKind, DocPayload } from '../types'

// js-cache-function-results: Module-level caches & in-flight promise deduplication
let manifestCache: ContentManifest | null = null
let manifestInFlight: Promise<ContentManifest> | null = null

const docCache = new Map<string, DocPayload>()
const docInFlight = new Map<string, Promise<DocPayload>>()

let readerPreloaded = false

export function preloadDocReaderChunk(): void {
  if (readerPreloaded || typeof window === 'undefined') return
  readerPreloaded = true
  void import('../components/DocReader')
}

const BASE_URL = import.meta.env.BASE_URL.endsWith('/')
  ? import.meta.env.BASE_URL
  : `${import.meta.env.BASE_URL}/`

export async function fetchManifest(): Promise<ContentManifest> {
  if (manifestCache) return manifestCache
  if (manifestInFlight) return manifestInFlight

  manifestInFlight = fetch(`${BASE_URL}content/manifest.json`)
    .then((res) => {
      if (!res.ok) throw new Error(`Failed to load manifest (${res.status})`)
      return res.json() as Promise<ContentManifest>
    })
    .then((data) => {
      manifestCache = data
      return data
    })
    .finally(() => {
      manifestInFlight = null
    })

  return manifestInFlight
}

export async function fetchDoc(kind: DocKind, slug: string): Promise<DocPayload> {
  const key = `${kind}/${slug}`
  const cached = docCache.get(key)
  if (cached) return cached

  const existing = docInFlight.get(key)
  if (existing) return existing

  const promise = fetch(`${BASE_URL}content/docs/${kind}/${slug}.json`)
    .then((res) => {
      if (!res.ok) throw new Error(`Document not found: ${key}`)
      return res.json() as Promise<DocPayload>
    })
    .then((payload) => {
      docCache.set(key, payload)
      return payload
    })
    .finally(() => {
      docInFlight.delete(key)
    })

  docInFlight.set(key, promise)
  return promise
}

// bundle-preload & async-parallel: Preload both the lazy reader chunk and the doc JSON on hover/focus
export function preloadDocument(kind: DocKind, slug: string): void {
  preloadDocReaderChunk()
  const key = `${kind}/${slug}`
  if (!docCache.has(key) && !docInFlight.has(key)) {
    void fetchDoc(kind, slug).catch(() => {})
  }
}

import { lazy, startTransition, Suspense, useCallback, useEffect, useMemo, useState } from 'react'
import type { ContentManifest, DocKind, DocSummary, RouteState, ThemeMode } from './types'
import { fetchManifest } from './lib/content'
import { applyAndSaveTheme, getInitialTheme } from './lib/storage'
import { Sidebar } from './components/Sidebar'
import { LibraryView } from './components/LibraryView'
import { IconMenu, IconMoon, IconSearch, IconSun } from './components/Icons'

// bundle-dynamic-imports & bundle-conditional:
// Keep marked + highlight.js + MathJax out of the initial landing bundle
const DocReader = lazy(() => import('./components/DocReader'))
const CommandPalette = lazy(() => import('./components/CommandPalette'))

function parseHashRoute(hash: string): RouteState {
  const cleaned = hash.replace(/^#\/?/, '').trim()
  const match = cleaned.match(/^(reports|research)\/([^/?#]+)$/)
  if (match) {
    return {
      view: 'doc',
      kind: match[1] as DocKind,
      slug: decodeURIComponent(match[2]),
    }
  }
  return { view: 'home' }
}

const ReaderFallback = (
  <div className="reader-loading" aria-busy="true">
    <div className="skeleton skeleton-pill" />
    <div className="skeleton skeleton-title" />
    <div className="skeleton skeleton-line" />
    <div className="skeleton skeleton-line short" />
  </div>
)

export function App() {
  // rerender-lazy-state-init: Read theme & initial hash route synchronously once
  const [theme, setTheme] = useState<ThemeMode>(getInitialTheme)
  const [route, setRoute] = useState<RouteState>(() => parseHashRoute(window.location.hash))
  const [manifest, setManifest] = useState<ContentManifest | null>(null)
  const [manifestError, setManifestError] = useState<string | null>(null)
  const [mobileMenuOpen, setMobileMenuOpen] = useState(false)
  const [searchOpen, setSearchOpen] = useState(false)

  useEffect(() => {
    let cancelled = false
    fetchManifest()
      .then((data) => {
        if (cancelled) return
        setManifest(data)
        if (parseHashRoute(window.location.hash).view === 'home') {
          window.__PAGES_READY__ = true
        }
      })
      .catch((err: unknown) => {
        if (cancelled) return
        setManifestError(err instanceof Error ? err.message : 'Failed to load content index')
      })
    return () => {
      cancelled = true
    }
  }, [])

  // Sync browser hash navigation (back/forward & in-article relative doc links)
  useEffect(() => {
    const onHashChange = () => {
      const next = parseHashRoute(window.location.hash)
      startTransition(() => {
        setRoute(next)
      })
      if (next.view === 'home') {
        document.title = 'CF Algorithm Reports — Deep CP Research & Notes'
        window.__PAGES_READY__ = true
      }
    }
    window.addEventListener('hashchange', onHashChange)
    return () => window.removeEventListener('hashchange', onHashChange)
  }, [])

  // Global Cmd/Ctrl+K shortcut for CommandPalette
  useEffect(() => {
    const onKeyDown = (e: KeyboardEvent) => {
      if ((e.metaKey || e.ctrlKey) && e.key.toLowerCase() === 'k') {
        e.preventDefault()
        setSearchOpen((prev) => !prev)
      }
    }
    window.addEventListener('keydown', onKeyDown)
    return () => window.removeEventListener('keydown', onKeyDown)
  }, [])

  // rerender-functional-setstate: Stable callbacks that never trigger child re-renders
  const handleToggleTheme = useCallback(() => {
    setTheme((prev) => {
      const next: ThemeMode = prev === 'dark' ? 'light' : 'dark'
      applyAndSaveTheme(next)
      return next
    })
  }, [])

  const handleNavigateHome = useCallback(() => {
    if (window.location.hash !== '#/' && window.location.hash !== '') {
      window.location.hash = '#/'
    } else {
      startTransition(() => setRoute({ view: 'home' }))
    }
    document.title = 'CF Algorithm Reports — Deep CP Research & Notes'
    window.scrollTo({ top: 0, behavior: 'instant' })
  }, [])

  const handleNavigateDoc = useCallback((kind: DocKind, slug: string) => {
    const targetHash = `#/${kind}/${slug}`
    if (window.location.hash !== targetHash) {
      window.location.hash = targetHash
    } else {
      startTransition(() => setRoute({ view: 'doc', kind, slug }))
    }
  }, [])

  const handleOpenSearch = useCallback(() => setSearchOpen(true), [])
  const handleCloseSearch = useCallback(() => setSearchOpen(false), [])
  const handleCloseMobile = useCallback(() => setMobileMenuOpen(false), [])

  // js-index-maps & js-combine-iterations: Build O(1) lookup Map and partitioned lists in one pass
  const { reports, research, docIndex } = useMemo(() => {
    const rep: DocSummary[] = []
    const res: DocSummary[] = []
    const map = new Map<string, DocSummary>()
    if (manifest) {
      for (const item of manifest.items) {
        map.set(item.id, item)
        if (item.kind === 'reports') {
          rep.push(item)
        } else {
          res.push(item)
        }
      }
    }
    return { reports: rep, research: res, docIndex: map }
  }, [manifest])

  const activeId = route.view === 'doc' ? `${route.kind}/${route.slug}` : null

  return (
    <div className="app-shell">
      <header className="mobile-header">
        <button
          type="button"
          className="icon-btn"
          onClick={() => setMobileMenuOpen(true)}
          aria-label="Open navigation"
        >
          {IconMenu}
        </button>
        <a
          href="#/"
          className="mobile-brand"
          onClick={(e) => {
            e.preventDefault()
            handleNavigateHome()
          }}
        >
          CF Algorithm Lab
        </a>
        <div className="mobile-header-actions">
          <button
            type="button"
            className="icon-btn"
            onClick={handleOpenSearch}
            aria-label="Search documents"
          >
            {IconSearch}
          </button>
          <button
            type="button"
            className="icon-btn"
            onClick={handleToggleTheme}
            aria-label="Toggle theme"
          >
            {theme === 'dark' ? IconSun : IconMoon}
          </button>
        </div>
      </header>

      <Sidebar
        reports={reports}
        research={research}
        activeId={activeId}
        theme={theme}
        mobileOpen={mobileMenuOpen}
        onCloseMobile={handleCloseMobile}
        onNavigateHome={handleNavigateHome}
        onNavigateDoc={handleNavigateDoc}
        onToggleTheme={handleToggleTheme}
        onOpenSearch={handleOpenSearch}
      />

      <main className="main-content">
        {manifestError ? (
          <div className="empty-state">
            <h2>Failed to load content index</h2>
            <p>{manifestError}</p>
          </div>
        ) : !manifest ? (
          ReaderFallback
        ) : route.view === 'home' ? (
          <LibraryView manifest={manifest} onOpenDoc={handleNavigateDoc} />
        ) : (
          <Suspense fallback={ReaderFallback}>
            <DocReader
              kind={route.kind}
              slug={route.slug}
              docIndex={docIndex}
              siblingList={route.kind === 'reports' ? reports : research}
              onNavigateHome={handleNavigateHome}
              onNavigateDoc={handleNavigateDoc}
            />
          </Suspense>
        )}
      </main>

      {searchOpen && manifest ? (
        <Suspense fallback={null}>
          <CommandPalette
            items={manifest.items}
            onClose={handleCloseSearch}
            onSelectDoc={handleNavigateDoc}
            onToggleTheme={handleToggleTheme}
          />
        </Suspense>
      ) : null}
    </div>
  )
}

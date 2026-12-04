import { memo } from 'react'
import type { DocKind, DocSummary, ThemeMode } from '../types'
import { preloadDocument } from '../lib/content'
import { IconBook, IconClose, IconFlask, IconHome, IconMoon, IconSearch, IconSun } from './Icons'

interface SidebarProps {
  reports: DocSummary[]
  research: DocSummary[]
  activeId: string | null
  theme: ThemeMode
  mobileOpen: boolean
  onCloseMobile: () => void
  onNavigateHome: () => void
  onNavigateDoc: (kind: DocKind, slug: string) => void
  onToggleTheme: () => void
  onOpenSearch: () => void
}

interface SidebarLinkProps {
  doc: DocSummary
  isActive: boolean
  onSelect: (kind: DocKind, slug: string) => void
}

// rerender-memo + bundle-preload: Memoized item with hover/focus preloading
const SidebarLink = memo(function SidebarLink({ doc, isActive, onSelect }: SidebarLinkProps) {
  const handlePreload = () => {
    preloadDocument(doc.kind, doc.slug)
  }

  return (
    <li>
      <a
        href={`#/${doc.kind}/${doc.slug}`}
        className={isActive ? 'sidebar-link is-active' : 'sidebar-link'}
        onMouseEnter={handlePreload}
        onFocus={handlePreload}
        onClick={(e) => {
          e.preventDefault()
          onSelect(doc.kind, doc.slug)
        }}
      >
        <span className="sidebar-link-title">{doc.shortTitle}</span>
        {doc.date ? <span className="sidebar-link-meta">{doc.date}</span> : null}
      </a>
    </li>
  )
})

export const Sidebar = memo(function Sidebar({
  reports,
  research,
  activeId,
  theme,
  mobileOpen,
  onCloseMobile,
  onNavigateHome,
  onNavigateDoc,
  onToggleTheme,
  onOpenSearch,
}: SidebarProps) {
  const handleSelect = (kind: DocKind, slug: string) => {
    onNavigateDoc(kind, slug)
    onCloseMobile()
  }

  return (
    <>
      {mobileOpen ? (
        <div className="sidebar-backdrop" onClick={onCloseMobile} aria-hidden="true" />
      ) : null}
      <aside className={mobileOpen ? 'sidebar is-open' : 'sidebar'} aria-label="Document navigation">
        <div className="sidebar-top">
          <a
            href="#/"
            className="brand"
            onClick={(e) => {
              e.preventDefault()
              onNavigateHome()
              onCloseMobile()
            }}
          >
            <span className="brand-mark">CF</span>
            <span className="brand-text">
              <span className="brand-title">Algorithm Lab</span>
              <span className="brand-sub">OI Wiki · NT Papers</span>
            </span>
          </a>
          <div className="sidebar-actions">
            <button
              type="button"
              className="icon-btn"
              onClick={onToggleTheme}
              title={theme === 'dark' ? 'Switch to light theme' : 'Switch to dark theme'}
              aria-label="Toggle color theme"
            >
              {theme === 'dark' ? IconSun : IconMoon}
            </button>
            <button
              type="button"
              className="icon-btn mobile-only"
              onClick={onCloseMobile}
              aria-label="Close navigation"
            >
              {IconClose}
            </button>
          </div>
        </div>

        <button type="button" className="sidebar-search-btn" onClick={onOpenSearch}>
          <span className="sidebar-search-left">
            {IconSearch}
            <span>Quick search...</span>
          </span>
          <kbd className="kbd">⌘K</kbd>
        </button>

        <nav className="sidebar-nav">
          <ul className="sidebar-list">
            <li>
              <a
                href="#/"
                className={activeId === null ? 'sidebar-link is-active' : 'sidebar-link'}
                onClick={(e) => {
                  e.preventDefault()
                  onNavigateHome()
                  onCloseMobile()
                }}
              >
                <span className="sidebar-home-row">
                  {IconHome}
                  <span>Overview &amp; Library</span>
                </span>
              </a>
            </li>
          </ul>

          <div className="sidebar-section">
            <span className="sidebar-section-label">
              {IconBook}
              <span>Deep Reports</span>
            </span>
            <span className="sidebar-count">{reports.length}</span>
          </div>
          <ul className="sidebar-list">
            {reports.map((doc) => (
              <SidebarLink
                key={doc.id}
                doc={doc}
                isActive={activeId === doc.id}
                onSelect={handleSelect}
              />
            ))}
          </ul>

          <div className="sidebar-section">
            <span className="sidebar-section-label">
              {IconFlask}
              <span>Research Notes</span>
            </span>
            <span className="sidebar-count">{research.length}</span>
          </div>
          <ul className="sidebar-list">
            {research.map((doc) => (
              <SidebarLink
                key={doc.id}
                doc={doc}
                isActive={activeId === doc.id}
                onSelect={handleSelect}
              />
            ))}
          </ul>
        </nav>
      </aside>
    </>
  )
})

import { useDeferredValue, useEffect, useMemo, useRef, useState } from 'react'
import type { DocKind, DocSummary } from '../types'
import { preloadDocument } from '../lib/content'
import { IconBook, IconClose, IconFlask, IconSearch } from './Icons'

interface CommandPaletteProps {
  items: DocSummary[]
  onClose: () => void
  onSelectDoc: (kind: DocKind, slug: string) => void
  onToggleTheme: () => void
}

export default function CommandPalette({
  items,
  onClose,
  onSelectDoc,
  onToggleTheme,
}: CommandPaletteProps) {
  const [query, setQuery] = useState('')
  const [activeIndex, setActiveIndex] = useState(0)
  const deferredQuery = useDeferredValue(query)
  const inputRef = useRef<HTMLInputElement | null>(null)

  useEffect(() => {
    inputRef.current?.focus()
  }, [])

  const matches = useMemo(() => {
    const term = deferredQuery.trim().toLowerCase()
    if (!term) return items
    return items.filter((item) => {
      const hay = `${item.title} ${item.slug} ${item.tags.join(' ')} ${item.excerpt}`.toLowerCase()
      return hay.includes(term)
    })
  }, [items, deferredQuery])

  useEffect(() => {
    setActiveIndex(0)
  }, [deferredQuery])

  useEffect(() => {
    const onKeyDown = (e: KeyboardEvent) => {
      if (e.key === 'Escape') {
        e.preventDefault()
        onClose()
      } else if (e.key === 'ArrowDown') {
        e.preventDefault()
        setActiveIndex((prev) => (matches.length > 0 ? (prev + 1) % matches.length : 0))
      } else if (e.key === 'ArrowUp') {
        e.preventDefault()
        setActiveIndex((prev) =>
          matches.length > 0 ? (prev - 1 + matches.length) % matches.length : 0,
        )
      } else if (e.key === 'Enter' && matches[activeIndex]) {
        e.preventDefault()
        const target = matches[activeIndex]
        onSelectDoc(target.kind, target.slug)
        onClose()
      }
    }
    window.addEventListener('keydown', onKeyDown)
    return () => window.removeEventListener('keydown', onKeyDown)
  }, [matches, activeIndex, onClose, onSelectDoc])

  return (
    <div
      className="cmd-overlay"
      role="dialog"
      aria-modal="true"
      aria-label="Quick search"
      onClick={onClose}
    >
      <div className="cmd-dialog" onClick={(e) => e.stopPropagation()}>
        <div className="cmd-input-row">
          {IconSearch}
          <input
            ref={inputRef}
            type="search"
            className="cmd-input"
            value={query}
            onChange={(e) => setQuery(e.target.value)}
            placeholder="Jump to report, research note, or tag..."
          />
          <button type="button" className="icon-btn" onClick={onClose} aria-label="Close search">
            {IconClose}
          </button>
        </div>

        <ul className="cmd-list" role="listbox">
          {matches.length === 0 ? (
            <li className="cmd-empty">No matching documents found.</li>
          ) : (
            matches.map((doc, idx) => (
              <li key={doc.id}>
                <button
                  type="button"
                  className={idx === activeIndex ? 'cmd-item is-active' : 'cmd-item'}
                  onMouseEnter={() => {
                    setActiveIndex(idx)
                    preloadDocument(doc.kind, doc.slug)
                  }}
                  onClick={() => {
                    onSelectDoc(doc.kind, doc.slug)
                    onClose()
                  }}
                >
                  <span className="cmd-item-icon">
                    {doc.kind === 'reports' ? IconBook : IconFlask}
                  </span>
                  <span className="cmd-item-body">
                    <span className="cmd-item-title">{doc.shortTitle}</span>
                    <span className="cmd-item-sub">
                      {doc.kind === 'reports' ? 'Deep Report' : 'Research Note'}
                      {doc.date ? ` · ${doc.date}` : ''}
                      {` · ${doc.readingTimeMin} min`}
                    </span>
                  </span>
                </button>
              </li>
            ))
          )}
        </ul>

        <div className="cmd-footer">
          <span>↑↓ navigate · ↵ open · esc close</span>
          <button
            type="button"
            className="cmd-theme-btn"
            onClick={() => {
              onToggleTheme()
              onClose()
            }}
          >
            Toggle Theme
          </button>
        </div>
      </div>
    </div>
  )
}

import { useEffect, useMemo, useRef, useState } from 'react'
import type { DocKind, DocPayload, DocSummary } from '../types'
import { fetchDoc, preloadDocument } from '../lib/content'
import { highlightCodeBlock, renderMarkdownWithMath } from '../lib/markdown'
import { typesetMath } from '../lib/mathjax'
import { IconArrowLeft, IconArrowRight, IconBook, IconFlask } from './Icons'

interface DocReaderProps {
  kind: DocKind
  slug: string
  docIndex: Map<string, DocSummary>
  siblingList: DocSummary[]
  onNavigateHome: () => void
  onNavigateDoc: (kind: DocKind, slug: string) => void
}

export default function DocReader({
  kind,
  slug,
  docIndex,
  siblingList,
  onNavigateHome,
  onNavigateDoc,
}: DocReaderProps) {
  const [doc, setDoc] = useState<DocPayload | null>(null)
  const [error, setError] = useState<string | null>(null)
  const [loading, setLoading] = useState(true)
  const [activeHeading, setActiveHeading] = useState<string>('')

  const articleRef = useRef<HTMLElement | null>(null)
  const progressBarRef = useRef<HTMLDivElement | null>(null)

  useEffect(() => {
    let cancelled = false
    setLoading(true)
    setError(null)
    window.__PAGES_READY__ = false

    fetchDoc(kind, slug)
      .then((payload) => {
        if (cancelled) return
        setDoc(payload)
        setLoading(false)
        setActiveHeading(payload.headings[0]?.id ?? '')
        document.title = `${payload.shortTitle} — CF Algorithm Reports`
        window.scrollTo({ top: 0, behavior: 'instant' })
      })
      .catch((err: unknown) => {
        if (cancelled) return
        setError(err instanceof Error ? err.message : 'Failed to load document')
        setLoading(false)
      })

    return () => {
      cancelled = true
    }
  }, [kind, slug])

  // Render markdown to HTML + math slots cleanly
  const rendered = useMemo(
    () => (doc ? renderMarkdownWithMath(doc.markdown) : null),
    [doc],
  )

  // Hydrate math slots, syntax highlight code blocks, attach copy buttons, and typeset MathJax
  useEffect(() => {
    const container = articleRef.current
    if (!container || !rendered) return

    let cancelled = false
    container.innerHTML = rendered.html

    container.querySelectorAll<HTMLElement>('[data-math-slot]').forEach((el) => {
      const idx = Number(el.getAttribute('data-math-slot'))
      const entry = rendered.mathSlots[idx]
      if (!entry) return
      if (entry.display) {
        el.className = 'gh-display-math'
        el.textContent = `$$${entry.latex}$$`
      } else {
        el.textContent = `$${entry.latex}$`
      }
    })

    container.querySelectorAll<HTMLElement>('pre code.language-math').forEach((code) => {
      const div = document.createElement('div')
      div.className = 'gh-display-math'
      div.textContent = `$$${(code.textContent ?? '').trim()}$$`
      code.parentElement?.replaceWith(div)
    })

    container.querySelectorAll<HTMLElement>('pre code').forEach((block) => {
      highlightCodeBlock(block)
      const pre = block.parentElement
      if (!pre || pre.querySelector('.code-copy-btn')) return

      const langMatch = block.className.match(/language-([a-z0-9+]+)/i)
      const langLabel = langMatch ? langMatch[1].toUpperCase() : 'CODE'

      const header = document.createElement('div')
      header.className = 'code-block-header'
      const badge = document.createElement('span')
      badge.className = 'code-lang-badge'
      badge.textContent = langLabel === 'CPP' ? 'C++23' : langLabel

      const btn = document.createElement('button')
      btn.type = 'button'
      btn.className = 'code-copy-btn'
      btn.textContent = 'Copy'
      btn.addEventListener('click', () => {
        const text = block.textContent ?? ''
        void navigator.clipboard?.writeText(text).then(() => {
          btn.textContent = 'Copied!'
          window.setTimeout(() => {
            btn.textContent = 'Copy'
          }, 1600)
        })
      })

      header.append(badge, btn)
      pre.insertBefore(header, block)
    })

    if (rendered.mathSlots.length > 0 || container.querySelector('.gh-display-math')) {
      void typesetMath(container).finally(() => {
        if (!cancelled) {
          window.__PAGES_READY__ = true
        }
      })
    } else {
      window.__PAGES_READY__ = true
    }

    return () => {
      cancelled = true
    }
  }, [rendered])

  // client-passive-event-listeners + rerender-use-ref-transient-values:
  // Update reading progress bar directly via DOM ref without React re-renders.
  useEffect(() => {
    const updateProgress = () => {
      const bar = progressBarRef.current
      if (!bar) return
      const docEl = document.documentElement
      const maxScroll = docEl.scrollHeight - docEl.clientHeight
      const ratio = maxScroll > 0 ? Math.min(1, Math.max(0, window.scrollY / maxScroll)) : 0
      bar.style.transform = `scaleX(${ratio})`
    }

    updateProgress()
    window.addEventListener('scroll', updateProgress, { passive: true })
    window.addEventListener('resize', updateProgress, { passive: true })
    return () => {
      window.removeEventListener('scroll', updateProgress)
      window.removeEventListener('resize', updateProgress)
    }
  }, [doc])

  // IntersectionObserver for active TOC heading tracking
  useEffect(() => {
    const container = articleRef.current
    if (!container || !doc || doc.headings.length === 0) return

    const headingEls = Array.from(container.querySelectorAll<HTMLElement>('h2[id], h3[id]'))
    if (headingEls.length === 0) return

    const observer = new IntersectionObserver(
      (entries) => {
        for (const entry of entries) {
          if (entry.isIntersecting) {
            setActiveHeading(entry.target.id)
            break
          }
        }
      },
      { rootMargin: '-80px 0px -70% 0px', threshold: 0 },
    )

    for (const el of headingEls) {
      observer.observe(el)
    }
    return () => observer.disconnect()
  }, [doc, rendered])

  const companion = doc?.companionId ? docIndex.get(doc.companionId) ?? null : null

  const { prevDoc, nextDoc } = useMemo(() => {
    const idx = siblingList.findIndex((item) => item.slug === slug && item.kind === kind)
    if (idx === -1) return { prevDoc: null, nextDoc: null }
    return {
      prevDoc: idx > 0 ? siblingList[idx - 1] : null,
      nextDoc: idx < siblingList.length - 1 ? siblingList[idx + 1] : null,
    }
  }, [siblingList, slug, kind])

  if (loading) {
    return (
      <div className="reader-loading" aria-busy="true">
        <div className="skeleton skeleton-pill" />
        <div className="skeleton skeleton-title" />
        <div className="skeleton skeleton-line" />
        <div className="skeleton skeleton-line short" />
        <div className="skeleton skeleton-block" />
      </div>
    )
  }

  if (error || !doc) {
    return (
      <div className="empty-state">
        <h2>Document not found</h2>
        <p>{error ?? 'The requested report or research note could not be loaded.'}</p>
        <button type="button" className="btn-primary" onClick={onNavigateHome}>
          Back to Library
        </button>
      </div>
    )
  }

  return (
    <div className="reader-shell">
      <div className="reading-progress-track" aria-hidden="true">
        <div ref={progressBarRef} className="reading-progress-bar" />
      </div>

      <div className="reader-layout">
        <div className="reader-main">
          <div className="reader-topbar">
            <nav className="breadcrumbs" aria-label="Breadcrumb">
              <a
                href="#/"
                onClick={(e) => {
                  e.preventDefault()
                  onNavigateHome()
                }}
              >
                Library
              </a>
              <span className="crumb-sep">/</span>
              <span>{doc.kind === 'reports' ? 'Deep Reports' : 'Research Notes'}</span>
            </nav>

            {companion ? (
              <button
                type="button"
                className="companion-btn"
                onMouseEnter={() => preloadDocument(companion.kind, companion.slug)}
                onFocus={() => preloadDocument(companion.kind, companion.slug)}
                onClick={() => onNavigateDoc(companion.kind, companion.slug)}
              >
                {companion.kind === 'research' ? IconFlask : IconBook}
                <span>
                  {companion.kind === 'research' ? 'Primary Research Notes' : 'Deep Algorithm Report'}
                </span>
              </button>
            ) : null}
          </div>

          <div className="reader-meta-strip">
            <span className={doc.kind === 'reports' ? 'pill pill-report' : 'pill pill-research'}>
              {doc.kind === 'reports' ? 'Deep Report' : 'Research Note'}
            </span>
            {doc.date ? <span className="meta-item">{doc.date}</span> : null}
            <span className="meta-item">{doc.readingTimeMin} min read</span>
            {doc.problemCount > 0 ? <span className="meta-item">{doc.problemCount} problems</span> : null}
            {doc.codeBlockCount > 0 ? <span className="meta-item">{doc.codeBlockCount} C++23 blocks</span> : null}
          </div>

          <article ref={articleRef} id="doc-content" className="prose" />

          {prevDoc || nextDoc ? (
            <nav className="doc-pager" aria-label="Adjacent documents">
              {prevDoc ? (
                <a
                  href={`#/${prevDoc.kind}/${prevDoc.slug}`}
                  className="pager-card"
                  onMouseEnter={() => preloadDocument(prevDoc.kind, prevDoc.slug)}
                  onFocus={() => preloadDocument(prevDoc.kind, prevDoc.slug)}
                  onClick={(e) => {
                    e.preventDefault()
                    onNavigateDoc(prevDoc.kind, prevDoc.slug)
                  }}
                >
                  <span className="pager-dir">{IconArrowLeft} Previous</span>
                  <span className="pager-title">{prevDoc.shortTitle}</span>
                </a>
              ) : (
                <div />
              )}
              {nextDoc ? (
                <a
                  href={`#/${nextDoc.kind}/${nextDoc.slug}`}
                  className="pager-card is-next"
                  onMouseEnter={() => preloadDocument(nextDoc.kind, nextDoc.slug)}
                  onFocus={() => preloadDocument(nextDoc.kind, nextDoc.slug)}
                  onClick={(e) => {
                    e.preventDefault()
                    onNavigateDoc(nextDoc.kind, nextDoc.slug)
                  }}
                >
                  <span className="pager-dir">Next {IconArrowRight}</span>
                  <span className="pager-title">{nextDoc.shortTitle}</span>
                </a>
              ) : null}
            </nav>
          ) : null}
        </div>

        {doc.headings.length > 0 ? (
          <aside className="toc-rail" aria-label="On this page">
            <div className="toc-sticky">
              <div className="toc-title">On this page</div>
              <ul className="toc-list">
                {doc.headings.map((h) => (
                  <li key={h.id} className={h.level === 3 ? 'toc-item is-sub' : 'toc-item'}>
                    <a
                      href={`#${h.id}`}
                      className={activeHeading === h.id ? 'toc-link is-active' : 'toc-link'}
                      onClick={(e) => {
                        e.preventDefault()
                        const target = document.getElementById(h.id)
                        if (target) {
                          target.scrollIntoView({ behavior: 'smooth', block: 'start' })
                          setActiveHeading(h.id)
                        }
                      }}
                    >
                      {h.text}
                    </a>
                  </li>
                ))}
              </ul>
            </div>
          </aside>
        ) : null}
      </div>
    </div>
  )
}

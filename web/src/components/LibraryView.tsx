import { memo, startTransition, useDeferredValue, useMemo, useState } from 'react'
import type { ContentManifest, DocKind, DocSummary } from '../types'
import { preloadDocument } from '../lib/content'
import { IconArrowRight, IconBook, IconFlask, IconSearch, IconSparkles } from './Icons'

type FilterKind = 'all' | DocKind

interface LibraryViewProps {
  manifest: ContentManifest
  onOpenDoc: (kind: DocKind, slug: string) => void
}

interface DocCardProps {
  doc: DocSummary
  onOpen: (kind: DocKind, slug: string) => void
}

// rerender-memo + bundle-preload + rendering-content-visibility
const DocCard = memo(function DocCard({ doc, onOpen }: DocCardProps) {
  const handlePreload = () => {
    preloadDocument(doc.kind, doc.slug)
  }

  return (
    <a
      href={`#/${doc.kind}/${doc.slug}`}
      className="doc-card"
      onMouseEnter={handlePreload}
      onFocus={handlePreload}
      onClick={(e) => {
        e.preventDefault()
        onOpen(doc.kind, doc.slug)
      }}
    >
      <div className="doc-card-top">
        <span className={doc.kind === 'reports' ? 'pill pill-report' : 'pill pill-research'}>
          {doc.kind === 'reports' ? 'Deep Report' : 'Research Note'}
        </span>
        {doc.date ? <span className="doc-card-date">{doc.date}</span> : null}
      </div>

      <h3 className="doc-card-title">{doc.shortTitle}</h3>
      {doc.excerpt ? <p className="doc-card-excerpt">{doc.excerpt}</p> : null}

      <div className="doc-card-tags">
        {doc.tags.map((tag) => (
          <span key={tag} className="tag-chip">
            {tag}
          </span>
        ))}
      </div>

      <div className="doc-card-footer">
        <div className="doc-card-metrics">
          <span>{doc.readingTimeMin} min read</span>
          {doc.problemCount > 0 ? <span>· {doc.problemCount} problems</span> : null}
          {doc.codeBlockCount > 0 ? <span>· {doc.codeBlockCount} C++23</span> : null}
        </div>
        <span className="doc-card-cta">
          Read {IconArrowRight}
        </span>
      </div>
    </a>
  )
})

export function LibraryView({ manifest, onOpenDoc }: LibraryViewProps) {
  const [query, setQuery] = useState('')
  const [kindFilter, setKindFilter] = useState<FilterKind>('all')
  const [selectedTag, setSelectedTag] = useState<string | null>(null)

  // rerender-use-deferred-value: Keep search input silky smooth during filtering
  const deferredQuery = useDeferredValue(query)

  const allTags = useMemo(() => {
    const tagSet = new Set<string>()
    for (const item of manifest.items) {
      for (const t of item.tags) {
        tagSet.add(t)
      }
    }
    return Array.from(tagSet).toSorted()
  }, [manifest.items])

  const latestReport = useMemo(
    () => manifest.items.find((item) => item.kind === 'reports') ?? null,
    [manifest.items],
  )

  // rerender-derived-state-no-effect + js-combine-iterations: Compute filtered lists in one pass
  const { filteredReports, filteredResearch } = useMemo(() => {
    const term = deferredQuery.trim().toLowerCase()
    const reports: DocSummary[] = []
    const research: DocSummary[] = []

    for (const item of manifest.items) {
      if (kindFilter !== 'all' && item.kind !== kindFilter) continue
      if (selectedTag && !item.tags.includes(selectedTag)) continue
      if (term) {
        const hay = `${item.title} ${item.slug} ${item.excerpt} ${item.tags.join(' ')}`.toLowerCase()
        if (!hay.includes(term)) continue
      }
      if (item.kind === 'reports') {
        reports.push(item)
      } else {
        research.push(item)
      }
    }

    return { filteredReports: reports, filteredResearch: research }
  }, [manifest.items, deferredQuery, kindFilter, selectedTag])

  const totalMatches = filteredReports.length + filteredResearch.length

  const handleKindChange = (next: FilterKind) => {
    startTransition(() => {
      setKindFilter(next)
    })
  }

  const handleTagToggle = (tag: string) => {
    startTransition(() => {
      setSelectedTag((prev) => (prev === tag ? null : tag))
    })
  }

  return (
    <div className="library">
      <header className="hero">
        <div className="hero-eyebrow">
          {IconSparkles}
          <span>Codeforces Suggested Algorithm System</span>
        </div>
        <h1 className="hero-title">Competitive Programming Research &amp; Deep Reports</h1>
        <p className="hero-subtitle">
          Mathematically rigorous algorithm guides synthesized from OI Wiki, Chinese National Team
          Papers (国家集训队论文), Codeforces, Luogu, and QOJ — complete with MathJax proofs and
          contest-ready C++23 templates.
        </p>

        <div className="stats-row">
          <div className="stat-card">
            <span className="stat-value">{manifest.stats.reportCount}</span>
            <span className="stat-label">Deep Reports</span>
          </div>
          <div className="stat-card">
            <span className="stat-value">{manifest.stats.researchCount}</span>
            <span className="stat-label">Research Notes</span>
          </div>
          <div className="stat-card">
            <span className="stat-value">{manifest.stats.totalProblems}</span>
            <span className="stat-label">Curated Problems</span>
          </div>
          <div className="stat-card">
            <span className="stat-value">{manifest.stats.totalReadingMin}m</span>
            <span className="stat-label">Total Study Time</span>
          </div>
        </div>
      </header>

      {latestReport && !query && kindFilter === 'all' && !selectedTag ? (
        <section className="spotlight" aria-label="Latest report">
          <div className="spotlight-header">
            <span className="pill pill-featured">Latest Report</span>
            {latestReport.date ? <span className="doc-card-date">{latestReport.date}</span> : null}
          </div>
          <h2 className="spotlight-title">{latestReport.shortTitle}</h2>
          {latestReport.excerpt ? <p className="spotlight-excerpt">{latestReport.excerpt}</p> : null}
          <div className="spotlight-footer">
            <div className="doc-card-tags">
              {latestReport.tags.map((tag) => (
                <span key={tag} className="tag-chip">
                  {tag}
                </span>
              ))}
            </div>
            <button
              type="button"
              className="btn-primary"
              onMouseEnter={() => preloadDocument(latestReport.kind, latestReport.slug)}
              onFocus={() => preloadDocument(latestReport.kind, latestReport.slug)}
              onClick={() => onOpenDoc(latestReport.kind, latestReport.slug)}
            >
              Open Report {IconArrowRight}
            </button>
          </div>
        </section>
      ) : null}

      <section className="filter-bar" aria-label="Filter documents">
        <div className="search-input-wrap">
          <span className="search-icon">{IconSearch}</span>
          <input
            type="search"
            className="search-input"
            value={query}
            onChange={(e) => setQuery(e.target.value)}
            placeholder="Search algorithms, proofs, tags, or topics..."
            aria-label="Search reports and research notes"
          />
        </div>

        <div className="segmented" role="tablist" aria-label="Document type">
          <button
            type="button"
            role="tab"
            aria-selected={kindFilter === 'all'}
            className={kindFilter === 'all' ? 'seg-btn is-active' : 'seg-btn'}
            onClick={() => handleKindChange('all')}
          >
            All ({manifest.items.length})
          </button>
          <button
            type="button"
            role="tab"
            aria-selected={kindFilter === 'reports'}
            className={kindFilter === 'reports' ? 'seg-btn is-active' : 'seg-btn'}
            onClick={() => handleKindChange('reports')}
          >
            Reports ({manifest.stats.reportCount})
          </button>
          <button
            type="button"
            role="tab"
            aria-selected={kindFilter === 'research'}
            className={kindFilter === 'research' ? 'seg-btn is-active' : 'seg-btn'}
            onClick={() => handleKindChange('research')}
          >
            Research ({manifest.stats.researchCount})
          </button>
        </div>
      </section>

      {allTags.length > 0 ? (
        <div className="tag-filter-row" aria-label="Filter by topic tag">
          {allTags.map((tag) => (
            <button
              key={tag}
              type="button"
              className={selectedTag === tag ? 'tag-filter-btn is-active' : 'tag-filter-btn'}
              onClick={() => handleTagToggle(tag)}
            >
              {tag}
            </button>
          ))}
          {selectedTag ? (
            <button
              type="button"
              className="tag-clear-btn"
              onClick={() => startTransition(() => setSelectedTag(null))}
            >
              Clear tag
            </button>
          ) : null}
        </div>
      ) : null}

      {totalMatches === 0 ? (
        <div className="empty-state">
          <p>No documents match your current filter.</p>
          <button
            type="button"
            className="btn-secondary"
            onClick={() => {
              setQuery('')
              setKindFilter('all')
              setSelectedTag(null)
            }}
          >
            Reset filters
          </button>
        </div>
      ) : null}

      {filteredReports.length > 0 ? (
        <section className="doc-section">
          <div className="section-header">
            <h2>
              {IconBook}
              <span>Deep Algorithm Reports</span>
            </h2>
            <span className="section-badge">{filteredReports.length}</span>
          </div>
          <div className="card-grid">
            {filteredReports.map((doc) => (
              <DocCard key={doc.id} doc={doc} onOpen={onOpenDoc} />
            ))}
          </div>
        </section>
      ) : null}

      {filteredResearch.length > 0 ? (
        <section className="doc-section">
          <div className="section-header">
            <h2>
              {IconFlask}
              <span>Primary Research Notes</span>
            </h2>
            <span className="section-badge">{filteredResearch.length}</span>
          </div>
          <div className="card-grid">
            {filteredResearch.map((doc) => (
              <DocCard key={doc.id} doc={doc} onOpen={onOpenDoc} />
            ))}
          </div>
        </section>
      ) : null}

      <footer className="site-footer">
        <span>Built automatically from <code>docs/</code> · {manifest.builtAt}</span>
      </footer>
    </div>
  )
}

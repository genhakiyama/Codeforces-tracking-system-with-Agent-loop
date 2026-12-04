export type DocKind = 'reports' | 'research'

export type ThemeMode = 'light' | 'dark'

export interface DocHeading {
  id: string
  text: string
  level: number
}

export interface DocSummary {
  id: string
  kind: DocKind
  slug: string
  date: string
  title: string
  shortTitle: string
  excerpt: string
  tags: string[]
  wordCount: number
  readingTimeMin: number
  problemCount: number
  codeBlockCount: number
  companionId: string | null
}

export interface DocPayload {
  id: string
  kind: DocKind
  slug: string
  date: string
  title: string
  shortTitle: string
  tags: string[]
  wordCount: number
  readingTimeMin: number
  problemCount: number
  codeBlockCount: number
  companionId: string | null
  headings: DocHeading[]
  markdown: string
}

export interface ContentManifest {
  builtAt: string
  stats: {
    reportCount: number
    researchCount: number
    totalProblems: number
    totalReadingMin: number
  }
  items: DocSummary[]
}

export type RouteState =
  | { view: 'home' }
  | { view: 'doc'; kind: DocKind; slug: string }

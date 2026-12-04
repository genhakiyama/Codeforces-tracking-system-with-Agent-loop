import { Marked } from 'marked'
// bundle-barrel-imports: Import only hljs core + the exact languages used in CP reports
import hljs from 'highlight.js/lib/core'
import cpp from 'highlight.js/lib/languages/cpp'
import bash from 'highlight.js/lib/languages/bash'
import python from 'highlight.js/lib/languages/python'
import json from 'highlight.js/lib/languages/json'
import plaintext from 'highlight.js/lib/languages/plaintext'

hljs.registerLanguage('cpp', cpp)
hljs.registerLanguage('c++', cpp)
hljs.registerLanguage('bash', bash)
hljs.registerLanguage('sh', bash)
hljs.registerLanguage('python', python)
hljs.registerLanguage('py', python)
hljs.registerLanguage('json', json)
hljs.registerLanguage('plaintext', plaintext)
hljs.registerLanguage('text', plaintext)

// js-hoist-regexp: Hoist regexes outside render loops
const FENCE_RE = /(^|\n)([ \t]*)(`{3,}|~{3,})([^\n]*)\n([\s\S]*?)\n[ \t]*\3(?=[ \t]*(?:\n|$))/g
const DISPLAY_DOLLAR_RE = /(^|\n)\$\$\s*\n([\s\S]*?)\n\$\$(?=[ \t]*(?:\n|$))/g
const GH_INLINE_MATH_RE = /\$`([^`]+)`\$/g
const INLINE_CODE_RE = /`+[^`\n]+`+/g
const PLAIN_INLINE_MATH_RE = /(?<!\\)\$([^$\n]+?)(?<!\\)\$/g
const RESTORE_INLINE_CODE_RE = /@@INLINE_CODE_(\d+)@@/g
const RESTORE_CODE_BLOCK_RE = /@@CODE_BLOCK_(\d+)@@/g

export interface MathSlot {
  latex: string
  display: boolean
}

export interface RenderedMarkdown {
  html: string
  mathSlots: MathSlot[]
}

function slugifyHeading(text: string): string {
  const cleaned = text
    .replace(/<[^>]+>/g, '')
    .replace(/`([^`]+)`/g, '$1')
    .replace(/\$`([^`]+)`\$|\$([^$]+)\$/g, '')
    .replace(/\[([^\]]+)\]\([^)]+\)/g, '$1')
    .replace(/[*_~]/g, '')
    .normalize('NFKD')
    .replace(/[\u0300-\u036f]/g, '')
    .replace(/đ/g, 'd')
    .replace(/Đ/g, 'd')
    .toLowerCase()
    .replace(/[^a-z0-9]+/g, '-')
    .replace(/^-+|-+$/g, '')
  return cleaned || 'section'
}

export function renderMarkdownWithMath(rawMd: string): RenderedMarkdown {
  const mathSlots: MathSlot[] = []
  const stash = (latex: string, display: boolean): string => {
    const id = mathSlots.length
    mathSlots.push({ latex, display })
    return display
      ? `\n<div data-math-slot="${id}"></div>\n`
      : `<span data-math-slot="${id}"></span>`
  }

  const codeStore: string[] = []
  let src = rawMd.replace(FENCE_RE, (match, lead, indent, _fence, lang, body) => {
    const langTrim = String(lang).trim().toLowerCase()
    if (langTrim === 'math') {
      return `${lead}${indent}${stash(String(body).trim(), true)}`
    }
    const cid = codeStore.length
    codeStore.push(match)
    return `${lead}${indent}@@CODE_BLOCK_${cid}@@`
  })

  src = src.replace(DISPLAY_DOLLAR_RE, (_m, lead, body) => `${lead}${stash(String(body).trim(), true)}`)
  src = src.replace(GH_INLINE_MATH_RE, (_m, body) => stash(String(body), false))

  const inlineCodeStore: string[] = []
  src = src.replace(INLINE_CODE_RE, (m) => {
    const id = inlineCodeStore.length
    inlineCodeStore.push(m)
    return `@@INLINE_CODE_${id}@@`
  })

  src = src.replace(PLAIN_INLINE_MATH_RE, (m, body) => {
    const str = String(body)
    if (str.startsWith(' ') || str.endsWith(' ')) return m
    return stash(str, false)
  })

  src = src.replace(RESTORE_INLINE_CODE_RE, (_, id) => inlineCodeStore[Number(id)])
  src = src.replace(RESTORE_CODE_BLOCK_RE, (_, id) => codeStore[Number(id)])

  const seenIds = new Map<string, number>()
  const marked = new Marked({ gfm: true, breaks: false })

  marked.use({
    renderer: {
      heading({ tokens, depth }) {
        const inner = this.parser.parseInline(tokens)
        if (depth === 2 || depth === 3) {
          const base = slugifyHeading(inner)
          const count = seenIds.get(base) ?? 0
          seenIds.set(base, count + 1)
          const id = count === 0 ? base : `${base}-${count}`
          return `<h${depth} id="${id}"><a class="heading-anchor" href="#${id}" aria-hidden="true">#</a>${inner}</h${depth}>\n`
        }
        return `<h${depth}>${inner}</h${depth}>\n`
      },
      link({ href, title, tokens }) {
        const text = this.parser.parseInline(tokens)
        const isExternal = href.startsWith('http://') || href.startsWith('https://')
        const titleAttr = title ? ` title="${title}"` : ''
        const targetAttr = isExternal ? ' target="_blank" rel="noopener noreferrer"' : ''
        return `<a href="${href}"${titleAttr}${targetAttr}>${text}</a>`
      },
      table(token) {
        let headerHtml = ''
        for (const cell of token.header) {
          const align = cell.align ? ` style="text-align:${cell.align}"` : ''
          headerHtml += `<th${align}>${this.parser.parseInline(cell.tokens)}</th>`
        }
        let bodyHtml = ''
        for (const row of token.rows) {
          let rowHtml = ''
          for (const cell of row) {
            const align = cell.align ? ` style="text-align:${cell.align}"` : ''
            rowHtml += `<td${align}>${this.parser.parseInline(cell.tokens)}</td>`
          }
          bodyHtml += `<tr>${rowHtml}</tr>`
        }
        return `<div class="table-wrap"><table><thead><tr>${headerHtml}</tr></thead><tbody>${bodyHtml}</tbody></table></div>\n`
      },
    },
  })

  const html = marked.parse(src, { async: false })
  return { html, mathSlots }
}

export function highlightCodeBlock(el: HTMLElement): void {
  hljs.highlightElement(el)
}

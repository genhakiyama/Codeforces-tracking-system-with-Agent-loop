// bundle-conditional: Load MathJax v3 only when a document is opened,
// deduplicated via a single module-level promise.

interface MathJaxGlobal {
  tex?: {
    inlineMath: [string, string][]
    displayMath: [string, string][]
    processEscapes: boolean
  }
  startup?: {
    typeset: boolean
    promise?: Promise<void>
  }
  typesetPromise?: (elements?: HTMLElement[]) => Promise<void>
  typesetClear?: (elements?: HTMLElement[]) => void
}

declare global {
  interface Window {
    MathJax?: MathJaxGlobal
    __PAGES_READY__?: boolean
  }
}

let mathJaxPromise: Promise<MathJaxGlobal | null> | null = null

export function ensureMathJax(): Promise<MathJaxGlobal | null> {
  if (typeof window === 'undefined') return Promise.resolve(null)
  if (window.MathJax?.typesetPromise) {
    return Promise.resolve(window.MathJax)
  }
  if (mathJaxPromise) return mathJaxPromise

  mathJaxPromise = new Promise((resolve) => {
    window.MathJax = {
      tex: {
        inlineMath: [['$', '$']],
        displayMath: [['$$', '$$']],
        processEscapes: false,
      },
      startup: {
        typeset: false,
      },
    }

    const script = document.createElement('script')
    script.src = 'https://cdn.jsdelivr.net/npm/mathjax@3/es5/tex-chtml.js'
    script.async = true
    script.onload = () => {
      const waitReady = () => {
        if (window.MathJax?.typesetPromise) {
          resolve(window.MathJax)
        } else {
          window.setTimeout(waitReady, 30)
        }
      }
      waitReady()
    }
    script.onerror = () => resolve(null)
    document.head.appendChild(script)
  })

  return mathJaxPromise
}

export async function typesetMath(element: HTMLElement): Promise<void> {
  const mj = await ensureMathJax()
  if (!mj?.typesetPromise) return
  if (mj.typesetClear) {
    mj.typesetClear([element])
  }
  await mj.typesetPromise([element])
}

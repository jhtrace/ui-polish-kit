// Pass this expression to Playwright's page.evaluate. Returns measurements only.
// Review signals, not a WCAG verdict. No screenshots, text, field values, URLs or IDs.
({scope = 'body', target = 48, minFont = 12, gap = 8} = {}) => {
  const root = document.querySelector(scope)
  if (!root) throw new Error('Audit scope not found')
  const issues = []
  const visible = el => {
    const r = el.getBoundingClientRect()
    return r.width > 0 && r.height > 0 && getComputedStyle(el).visibility === 'visible'
      && !el.closest('[hidden],[inert]')
      && (!el.checkVisibility || el.checkVisibility({opacityProperty:true, checkOpacity:true}))
  }
  const path = el => {
    const tags = []
    while (el && el !== root && tags.length < 6) {
      const index = Array.prototype.indexOf.call(el.parentElement.children, el) + 1
      tags.unshift(el.localName + ':nth-child(' + index + ')')
      el = el.parentElement
    }
    return tags.join(' > ') || ':scope'
  }
  const flag = (el, rule, data = {}) => issues.push({rule, at: path(el), ...data})
  const round = n => Math.round(n * 100) / 100
  const nodes = [root, ...root.querySelectorAll('*')].filter(visible)
  const controls = nodes.filter(el => el.matches(
    'button,a[href],input:not([type=hidden]),select,textarea,summary,[role=button],[role=tab],[role=radio],[role=switch],[role=checkbox]'))
  const rects = new Map(controls.map(el => [el, el.getBoundingClientRect()]))
  const hasName = el => Boolean(el.getAttribute('aria-label')?.trim()
    || el.getAttribute('aria-labelledby')?.split(/\s+/).some(id => document.getElementById(id)?.textContent.trim())
    || [...(el.labels || [])].some(l => l.textContent.trim())
    || el.getAttribute('title')?.trim() || el.getAttribute('alt')?.trim()
    || el.matches('input[type=submit],input[type=reset]')
    || (el.matches('input[type=button]') && el.value.trim())
    || (!el.matches('input,select,textarea') && (el.innerText?.trim()
        || [...el.querySelectorAll('img[alt]')].some(img => img.alt.trim()))))
  const lastByParent = new Map()
  for (const el of controls) {
    const r = rects.get(el)
    if (r.width < target || r.height < target)
      flag(el, 'small-target', {width:round(r.width), height:round(r.height)})
    if (!hasName(el)) flag(el, 'check-name')
    if (el.matches('[role=button]') && el.tabIndex < 0 && !el.matches(':disabled,[aria-disabled=true]'))
      flag(el, 'keyboard-focus')
    const prev = lastByParent.get(el.parentElement)
    if (prev) {
      const a = rects.get(prev)
      const dx = Math.max(r.left - a.right, a.left - r.right)
      const dy = Math.max(r.top - a.bottom, a.top - r.bottom)
      if (dx < gap && dy < gap && (dx <= 0 || dy <= 0))
        flag(el, dx < 0 && dy < 0 ? 'overlap' : 'close-neighbors',
          {other:path(prev), distance:round(Math.max(0,dx,dy))})
    }
    lastByParent.set(el.parentElement, el)
  }

  const opaque = value => {
    const m = /^rgb\((\d+),\s*(\d+),\s*(\d+)\)$/.exec(value)
    return m && m.slice(1).map(Number)
  }
  const luminance = rgb => rgb.reduce((sum, n, i) => {
    const v = n / 255
    const linear = v <= 0.04045 ? v / 12.92 : ((v + 0.055) / 1.055) ** 2.4
    return sum + linear * [0.2126,0.7152,0.0722][i]
  },0)
  function flatBackground(el) {
    let bg = null
    for (let p=el; p; p=p.parentElement) {
      const s = getComputedStyle(p)
      if (+s.opacity !== 1 || s.filter !== 'none' || s.mixBlendMode !== 'normal') return null
      if (bg) continue
      if (s.backgroundImage !== 'none' || (s.backdropFilter && s.backdropFilter !== 'none')) return null
      if (s.backgroundColor === 'rgba(0, 0, 0, 0)') continue
      bg = opaque(s.backgroundColor)
      if (!bg) return null
    }
    return bg
  }
  let textRuns = 0, contrastChecked = 0
  for (const el of nodes) {
    if (!(el instanceof HTMLElement)) continue
    const field = el.matches('input,select,textarea')
    if (!field && ![...el.childNodes].some(n => n.nodeType === 3 && n.data.trim())) continue
    textRuns++
    const style = getComputedStyle(el)
    const size = parseFloat(style.fontSize)
    if (size < minFont) flag(el,'small-type',{size})
    if (el.matches('textarea,input:not([type=checkbox],[type=radio],[type=range],[type=button],[type=submit])') && size < 16)
      flag(el,'mobile-input-zoom',{size})
    if (!field && el.clientWidth && el.scrollWidth > el.clientWidth + 1 && /hidden|clip/.test(style.overflowX))
      flag(el,'check-truncation',{extra:el.scrollWidth-el.clientWidth})
    if (field || el.closest(':disabled,[aria-disabled=true]')) continue
    const fg = opaque(style.color), bg = flatBackground(el)
    if (!fg || !bg) continue
    contrastChecked++
    const a = luminance(fg), b = luminance(bg)
    const ratio = (Math.max(a,b) + .05) / (Math.min(a,b) + .05)
    const threshold = size >= 24 || (+style.fontWeight >= 700 && size >= 56/3) ? 3 : 4.5
    if (ratio < threshold) flag(el,'low-contrast',{ratio:round(ratio),threshold})
  }
  const d = document.documentElement
  if (d.scrollWidth > d.clientWidth + 1) flag(root,'page-overflow',{extra:d.scrollWidth-d.clientWidth})
  return {controls:controls.length, textRuns, contrastChecked, issues}
}

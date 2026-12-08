// BibTeX for the papers listed on the site, used by <CopyBib id="..." />.
export const BIBTEX: Record<string, string> = {
  zhang2026adam: `@article{zhang2026adam,
  title   = {Adam Converges Without Any Modification On Update Rules},
  author  = {Zhang, Yushun and Li, Bingran and Chen, Congliang and Luo, Zhi-Quan and Sun, Ruoyu},
  journal = {arXiv preprint arXiv:2603.02092},
  year    = {2026}
}`,
}

export async function copyText(text: string): Promise<boolean> {
  try {
    await navigator.clipboard.writeText(text)
    return true
  } catch {
    // older browsers / non-secure contexts
    const t = document.createElement('textarea')
    t.value = text
    t.style.position = 'fixed'
    t.style.opacity = '0'
    document.body.appendChild(t)
    t.select()
    const ok = document.execCommand('copy')
    t.remove()
    return ok
  }
}

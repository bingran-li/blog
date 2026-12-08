// Every note in Notes and Inspiration, newest first, from each page's `created:` frontmatter
// (the field Obsidian writes). Used by the section index pages and the right rail,
// so a new note only needs a `created:` date to land in the right place.
import { createContentLoader } from 'vitepress'

export interface Entry {
  section: 'notes' | 'inspiration'
  title: string
  url: string // without the site base
  created: string // YYYY-MM-DD, '' if missing
}

declare const data: Entry[]
export { data }

export default createContentLoader(['notes/*.md', 'inspiration/*.md'], {
  transform(raw): Entry[] {
    return raw
      .filter((p) => !/\/(index\.html)?$/.test(p.url) && !p.url.endsWith('/'))
      .map((p) => {
        const c = p.frontmatter.created
        const created = c instanceof Date ? c.toISOString().slice(0, 10) : c ? String(c).slice(0, 10) : ''
        const file = decodeURIComponent(p.url.split('/').pop()!.replace(/\.html$/, ''))
        return {
          section: p.url.startsWith('/inspiration/') ? 'inspiration' : 'notes',
          title: file, // the file name, as the notes have always been listed
          url: p.url,
          created,
        } as Entry
      })
      .sort((a, b) => (b.created || '0').localeCompare(a.created || '0'))
  },
})

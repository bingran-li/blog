import { defineConfig } from 'vitepress'
import fs from 'node:fs'
import path from 'node:path'
import mathjax3 from 'markdown-it-mathjax3'


const customElements = [
  'math', 'mi', 'mn', 'mo', 'ms', 'mspace', 'mtext',
  'menclose', 'merror', 'mfenced', 'mfrac', 'mpadded',
  'mphantom', 'mroot', 'mrow', 'msqrt', 'mstyle',
  'mmultiscripts', 'mover', 'mprescripts', 'msub',
  'msubsup', 'msup', 'munder', 'munderover',
  'semantics', 'annotation', 'annotation-xml',
];

// https://vitepress.dev/reference/site-config
export default defineConfig({
  lang: 'en-US',
  title: "Bingran Li",
  description: "Bingran Li is a Ph.D. student at Cornell University working on reinforcement learning.",
  base: "/blog/",
  site: "https://bingran-li.github.io/blog/",
  head: [
    ['link', { rel: 'icon', type: 'image/svg+xml', href: '/blog/brand/favicon.svg' }],
    ['link', { rel: 'icon', type: 'image/png', sizes: '64x64', href: '/blog/brand/favicon-64.png' }],
    ['link', { rel: 'apple-touch-icon', href: '/blog/brand/apple-touch-icon.png' }],
    ['meta', { name: 'google-site-verification', content: 'XSwq30RrSz3qsEb98KeDPw9PVqXha8FxZMexasVxEgo' }],
    // Open Graph
    ['meta', { property: 'og:title', content: 'Bingran Li - Academic Homepage' }],
    ['meta', { property: 'og:description', content: 'Bingran Li — Ph.D. student at Cornell University, working on reinforcement learning.' }],
    ['meta', { property: 'og:image', content: 'https://bingran-li.github.io/blog/brand/share-card.png' }],
    ['meta', { property: 'og:image:width', content: '1200' }],
    ['meta', { property: 'og:image:height', content: '630' }],
    ['meta', { name: 'twitter:card', content: 'summary_large_image' }],
    ['meta', { name: 'twitter:image', content: 'https://bingran-li.github.io/blog/brand/share-card.png' }],
    ['meta', { property: 'og:url', content: 'https://bingran-li.github.io/blog/' }],
    ['meta', { property: 'og:type', content: 'website' }],
    // Google Scholar friendly meta tags
    ['meta', { name: 'citation_author', content: 'Bingran Li' }],
  ],
  sitemap: {
    hostname: 'https://bingran-li.github.io/blog/',
  },

  // Note pages that do not open with a '# Title' line get one automatically:
  // frontmatter `title` if set, otherwise the file name (rendered by theme/components/DocMeta.vue).
  transformPageData(pageData, { siteConfig }) {
    const fm = pageData.frontmatter
    if (fm.layout === 'home' || fm.pageClass === 'academic-page') return
    let src = ''
    try {
      src = fs.readFileSync(path.join(siteConfig.srcDir, pageData.relativePath), 'utf8')
    } catch {
      return
    }
    const body = src.replace(/^---\r?\n[\s\S]*?\r?\n---\s*\r?\n/, '')
    const first = body.split(/\r?\n/).find((l) => l.trim() !== '') || ''
    const name = fm.title || path.basename(pageData.relativePath, '.md')
    const firstH1 = /^#\s/.test(first) ? first.replace(/^#\s+/, '').trim() : null
    // In Notes / Inspiration the file name is the title (their first '#' is often a section, not a title);
    // elsewhere a leading '# ...' line already is the title.
    const inSection = /^(notes|inspiration)\//.test(pageData.relativePath)
    if (firstH1 !== null && (!inSection || firstH1 === name)) return
    fm.autoTitle = name
    pageData.title = name
  },

  // Don't download every linked note in the background: the right rail links to all notes,
  // and prefetching them cost ~500 KB on each note page.
  router: { prefetchLinks: false },

  themeConfig: {
    logo: { light: '/brand/logo.svg', dark: '/brand/logo-dark.svg', alt: '' },
    siteTitle: "Bingran Li",
    outlineTitle: "Content",
    outline: [1, 6],
    // https://vitepress.dev/reference/default-theme-config
    nav: [
      { text: 'Home', link: '/' },
      { text: 'Publications', link: '/publications' },
      { text: 'Inspiration', link: '/inspiration' },
      { text: 'Notes', link: '/notes' }
    ],

    lastUpdated: {
      text: 'Updated at',
      formatOptions: {
        dateStyle: 'full',
        forceLocale: true,
      }
    },

    search: {
      provider: 'local',
      options: {
        locales: {
          root: {
            translations: {
              button: {
                // also the placeholder inside the search box
                buttonText: 'Search notes & talks',
                buttonAriaLabel: 'Search notes and talks',
              },
              modal: {
                noResultsText: 'Nothing found for',
                resetButtonTitle: 'Clear',
                footer: {
                  selectText: 'Select',
                  navigateText: 'Navigate',
                },
              },
            },
          },
        },

        // Add title ang tags field in frontmatter to search
        // You can exclude a page from search by adding search: false to the page's frontmatter.
        _render(src, env, md) {
          // without `md.render(src, env)`, the some information will be missing from the env.
          let html = md.render(src, env)
          let tagsPart = ''
          let headingPart = ''
          let contentPart = ''
          let fullContent = ''
          const sortContent = () => [headingPart, tagsPart, contentPart] as const
          let { frontmatter, content } = env

          if (!frontmatter)
            return html

          if (frontmatter.search === false)
            return ''

          contentPart = content ||= src

          const headingMatch = content.match(/^#{1} .*/m)
          const hasHeading = !!(headingMatch && headingMatch[0] && headingMatch.index !== undefined)

          if (hasHeading) {
            const headingEnd = headingMatch.index! + headingMatch[0].length
            headingPart = content.slice(0, headingEnd)
            contentPart = content.slice(headingEnd)
          }
          else if (frontmatter.title) {
            headingPart = `# ${frontmatter.title}`
          }

          const tags = frontmatter.tags
          if (tags && Array.isArray(tags) && tags.length)
            tagsPart = `Tags: #${tags.join(', #')}`

          fullContent = sortContent().filter(Boolean).join('\n\n')

          html = md.render(fullContent, env)

          return html
        },
      },
    },

    
  },
  
  markdown: {
    math: true, // 启用数学公式支持
    config: (md) => {
      // 使用 markdown-it-mathjax3 插件
      md.use(mathjax3);
    },
  },
  vue: {
    template: {
      compilerOptions: {
        // 允许自定义 MathJax 的 HTML 元素
        isCustomElement: (tag) => customElements.includes(tag),
      },
    },
  },

})


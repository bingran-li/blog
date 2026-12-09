// https://vitepress.dev/guide/custom-theme
import { h } from 'vue'
import type { Theme } from 'vitepress'
import DefaultTheme from 'vitepress/theme'
import '@fontsource-variable/source-serif-4/opsz.css'
import '@fontsource-variable/source-serif-4/opsz-italic.css'
import '@fontsource-variable/quicksand'
import './style.css'
import SectionNotes from './components/SectionNotes.vue'
import DocMeta from './components/DocMeta.vue'
import SiteFooter from './components/SiteFooter.vue'
import NotFound from './components/NotFound.vue'
import ResearchChat from './components/ResearchChat.vue'
import NoteCite from './components/NoteCite.vue'
import CopyBib from './components/CopyBib.vue'
import NoteList from './components/NoteList.vue'
import SunSeal from './components/SunSeal.vue'

export default {
  extends: DefaultTheme,
  Layout: () => {
    // https://vitepress.dev/guide/extending-default-theme#layout-slots
    // No left sidebar: other notes are listed at the top of the right rail, above the outline,
    // so their position never depends on whether a page has headings.
    return h(DefaultTheme.Layout, null, {
      'aside-outline-before': () => h(SectionNotes),
      'doc-before': () => h(DocMeta),
      'doc-footer-before': () => h(NoteCite),
      'layout-bottom': () => h(SiteFooter),
      'not-found': () => h(NotFound),
      'nav-bar-content-after': () => h(ResearchChat),
      'nav-screen-content-after': () => h(ResearchChat, { screen: true }),
    })
  },
  enhanceApp({ app }) {
    app.component('CopyBib', CopyBib)
    app.component('NoteList', NoteList)
    app.component('SunSeal', SunSeal)
  }
} satisfies Theme

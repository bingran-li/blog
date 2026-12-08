<script setup lang="ts">
// "Cite this note": only on notes whose frontmatter opts in with
//   cite:
//     year: 2025
// (most notes are not worth citing, so it is off by default).
import { computed, ref } from 'vue'
import { useData } from 'vitepress'
import { copyText } from '../citations'

const { page, frontmatter } = useData()
const cite = computed(() => frontmatter.value.cite)

const bib = computed(() => {
  if (!cite.value) return ''
  const title = page.value.title
  const year =
    (typeof cite.value === 'object' && cite.value.year) ||
    new Date(page.value.lastUpdated || Date.now()).getFullYear()
  const word = (title.toLowerCase().match(/[a-z]{4,}/) || ['note'])[0]
  const url =
    'https://bingran-li.github.io/blog/' + encodeURI(page.value.relativePath.replace(/\.md$/, '.html'))
  return `@misc{li${year}${word},
  author = {Li, Bingran},
  title  = {${title}},
  year   = {${year}},
  url    = {${url}},
  note   = {Blog note}
}`
})

const label = ref('Copy')
async function copy() {
  const ok = await copyText(bib.value)
  label.value = ok ? 'Copied' : 'Copy failed'
  setTimeout(() => (label.value = 'Copy'), 1600)
}
</script>

<template>
  <section v-if="cite" class="note-cite">
    <div class="head">
      <span>Cite this note</span>
      <button type="button" @click="copy">{{ label }}</button>
    </div>
    <pre>{{ bib }}</pre>
  </section>
</template>

<style scoped>
.note-cite {
  margin: 48px 0 8px;
  font-family: var(--font-sans);
}
.head {
  display: flex;
  justify-content: space-between;
  align-items: baseline;
  margin-bottom: 6px;
  font-size: 13px;
  color: var(--vp-c-text-2);
}
button {
  font: inherit;
  color: var(--vp-c-brand-1);
}
button:hover {
  text-decoration: underline;
}
pre {
  margin: 0;
  padding: 12px 14px;
  overflow-x: auto;
  border-left: 2px solid var(--gold);
  background: var(--vp-c-bg-soft);
  font-family: var(--vp-font-family-mono);
  font-size: 12.5px;
  line-height: 1.55;
  color: var(--vp-c-text-2);
}
</style>

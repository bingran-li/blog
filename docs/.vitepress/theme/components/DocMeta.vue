<script setup lang="ts">
// One metadata line above a note's title: section · last updated (as on kexue.fm).
// Shown on content pages only, not on Home / Publications / section index pages.
import { computed } from 'vue'
import { useData, withBase } from 'vitepress'

const { page, frontmatter } = useData()

const show = computed(
  () => frontmatter.value.pageClass !== 'academic-page' && frontmatter.value.layout !== 'home'
)

const section = computed(() => {
  const top = page.value.relativePath.split('/')[0]
  if (top === 'notes') return { text: 'Notes', href: withBase('/notes/') }
  if (top === 'inspiration') return { text: 'Inspiration', href: withBase('/inspiration/') }
  return null
})

const date = computed(() => {
  const t = page.value.lastUpdated
  if (!t) return ''
  return new Date(t).toLocaleDateString('en-US', { year: 'numeric', month: 'short', day: 'numeric' })
})
</script>

<template>
  <p v-if="show && (section || date)" class="doc-meta">
    <a v-if="section" :href="section.href">{{ section.text }}</a>
    <span v-if="section && date" class="sep">·</span>
    <span v-if="date">Updated {{ date }}</span>
  </p>
  <h1 v-if="show && frontmatter.autoTitle" class="doc-auto-title">{{ frontmatter.autoTitle }}</h1>
</template>

<style scoped>
.doc-meta {
  margin: 0 0 12px;
  font-family: var(--font-sans);
  font-size: 13px;
  color: var(--vp-c-text-3);
}

.doc-meta a {
  color: var(--vp-c-brand-1);
}

.sep {
  margin: 0 8px;
}

/* Same look as a markdown '# Title' inside .vp-doc */
.doc-auto-title {
  margin: 0 0 24px;
  font-size: 32px;
  line-height: 40px;
  font-weight: 600;
  letter-spacing: -0.02em;
  color: var(--vp-c-text-1);
}
</style>

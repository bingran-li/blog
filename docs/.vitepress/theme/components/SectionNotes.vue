<script setup lang="ts">
// Right rail, above the page outline: the other notes in this section (Notes / Inspiration).
// Replaces the left sidebar, so the reading column stays where it is on every page.
import { computed } from 'vue'
import { useData, withBase } from 'vitepress'
import { sidebar } from '../../sidebar'

const { page } = useData()

const current = computed(() => '/' + page.value.relativePath.replace(/\.md$/, ''))

const section = computed(() => {
  const key = Object.keys(sidebar).find((k) => current.value.startsWith(k))
  if (!key) return null
  const group = (sidebar as Record<string, { text: string; items: { text: string; link: string }[] }[]>)[key][0]
  if (!group || group.items.length < 2) return null
  return {
    title: group.text.charAt(0).toUpperCase() + group.text.slice(1),
    index: withBase(key),
    items: group.items.map((it) => ({
      text: it.text,
      href: withBase(it.link + '.html'),
      active: it.link === current.value,
    })),
  }
})
</script>

<template>
  <nav v-if="section" class="section-notes" aria-label="Other notes in this section">
    <a class="section-notes-title" :href="section.index">{{ section.title }}</a>
    <ul>
      <li v-for="it in section.items" :key="it.href">
        <a :href="it.href" :class="{ active: it.active }">{{ it.text }}</a>
      </li>
    </ul>
  </nav>
</template>

<style scoped>
.section-notes {
  margin-bottom: 28px;
  padding-left: 16px;
  border-left: 1px solid var(--vp-c-divider);
  font-family: var(--font-sans);
}

.section-notes-title {
  display: block;
  margin-bottom: 6px;
  font-size: 14px;
  font-weight: 600;
  line-height: 32px;
  color: var(--vp-c-text-1);
}

.section-notes ul {
  list-style: none;
  margin: 0;
  padding: 0;
}

.section-notes li a {
  display: block;
  padding: 4px 0;
  font-size: 14px;
  line-height: 1.4;
  color: var(--vp-c-text-2);
  transition: color 0.2s;
}

.section-notes li a:hover,
.section-notes li a.active {
  color: var(--vp-c-brand-1);
}
</style>

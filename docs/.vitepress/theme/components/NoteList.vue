<script setup lang="ts">
// The list on a section index page: newest first, date on the right (as on Lilian Weng's blog).
import { computed } from 'vue'
import { withBase } from 'vitepress'
import { data as entries } from '../sections.data.mts'

const props = defineProps<{ section: 'notes' | 'inspiration' }>()
const M = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec']
const fmt = (d: string) => (d ? `${M[+d.slice(5, 7) - 1]} ${d.slice(0, 4)}` : '')
const items = computed(() => entries.filter((e) => e.section === props.section))
</script>

<template>
  <ul class="note-list">
    <li v-for="e in items" :key="e.url">
      <a :href="withBase(e.url)">{{ e.title }}</a>
      <span class="when">{{ fmt(e.created) }}</span>
    </li>
  </ul>
</template>

<style scoped>
.note-list {
  list-style: none;
  padding-left: 0 !important;
  margin: 16px 0 0;
}
.note-list li {
  display: flex;
  justify-content: space-between;
  align-items: baseline;
  gap: 16px;
  margin: 4px 0;
}
.when {
  flex: none;
  font-size: 0.9rem;
  color: var(--vp-c-text-3);
}
</style>

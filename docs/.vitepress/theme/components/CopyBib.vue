<script setup lang="ts">
// A "BibTeX" link in a paper's link row: one click copies the entry.
import { ref } from 'vue'
import { BIBTEX, copyText } from '../citations'

const props = defineProps<{ id: string }>()
const label = ref('BibTeX')

async function copy() {
  const ok = await copyText(BIBTEX[props.id] ?? '')
  label.value = ok ? 'Copied' : 'Copy failed'
  setTimeout(() => (label.value = 'BibTeX'), 1600)
}
</script>

<template>
  <a href="#" role="button" title="Copy BibTeX" @click.prevent="copy">{{ label }}</a>
</template>

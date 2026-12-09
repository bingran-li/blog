<script setup lang="ts">
// The golden snake coiled round the sun, alive.
// At rest the snake and the sun are still and only the rays ripple round the sun.
// It breathes once when first seen, and again on hover or a click: the halo swells,
// the rays shoot out in a wave from the top, and the coils widen with the sun.
// The SVG is fetched only when the seal comes near the viewport; until then (and with
// reduced motion, or without JS) the static pair of images is shown.
import { ref, onMounted, onBeforeUnmount, watch } from 'vue'
import { useData, withBase } from 'vitepress'

const ALT = 'A golden snake coiled into an infinity sign, within and around a golden sun'
const BREATH_MS = 5000 // the longest breath animation (4.2s + the wave's spread), see style.css

const { isDark } = useData()
const root = ref<HTMLElement>()
const host = ref<HTMLElement>()
const live = ref(false)
const breathing = ref(false)
const cache: Record<string, string> = {}
let near: IntersectionObserver | undefined
let seen: IntersectionObserver | undefined
let timer: ReturnType<typeof setTimeout> | undefined

async function load() {
  const url = withBase(isDark.value ? '/brand/sun-seal-live-dark.svg' : '/brand/sun-seal-live.svg')
  if (!cache[url]) {
    const r = await fetch(url)
    if (!r.ok) throw new Error(r.statusText)
    cache[url] = await r.text()
  }
  if (host.value) host.value.innerHTML = cache[url]
  live.value = true
}

function breathe() {
  if (!live.value || breathing.value) return
  breathing.value = true
  timer = setTimeout(() => (breathing.value = false), BREATH_MS)
}

onMounted(() => {
  if (!root.value || matchMedia('(prefers-reduced-motion: reduce)').matches) return
  let visible = false
  const greet = () => { // the first breath, once it is loaded and in view
    if (!visible || !live.value) return
    seen?.disconnect()
    breathe()
  }
  near = new IntersectionObserver(([e]) => {
    if (!e.isIntersecting) return
    near?.disconnect()
    load().then(greet, () => {}) // on failure keep the static images
  }, { rootMargin: '300px 0px' })
  near.observe(root.value)
  seen = new IntersectionObserver(([e]) => {
    visible = e.isIntersecting
    greet()
  }, { threshold: 0.6 })
  seen.observe(root.value)
})

watch(isDark, () => { if (live.value) load().catch(() => {}) })

onBeforeUnmount(() => {
  near?.disconnect()
  seen?.disconnect()
  clearTimeout(timer)
})
</script>

<template>
  <div ref="root" class="sun-seal" :class="{ live, breathing }" role="img" :aria-label="ALT"
       @mouseenter="breathe" @click="breathe">
    <template v-if="!live">
      <img class="only-light" loading="lazy" :src="withBase('/brand/sun-seal.svg')" alt="">
      <img class="only-dark" loading="lazy" :src="withBase('/brand/sun-seal-dark.svg')" alt="">
    </template>
    <div v-show="live" ref="host" class="sun-live" aria-hidden="true"></div>
  </div>
</template>

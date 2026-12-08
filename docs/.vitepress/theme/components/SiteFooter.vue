<script setup lang="ts">
// Company-style footer in the manner of Sakana AI's: one thin line, wordmark and place on the left,
// links on the right. Replaces VitePress's centered copyright line.
import { withBase } from 'vitepress'
const year = new Date().getFullYear()
const links = [
  { text: 'Email', href: 'mailto:bl839@cornell.edu' },
  { text: 'X', href: 'https://x.com/BingranLI236364' },
  { text: 'LinkedIn', href: 'https://www.linkedin.com/in/bingran-li-6577ba305/' },
  { text: 'GitHub', href: 'https://github.com/bingran-li' },
  { text: 'arXiv', href: 'https://arxiv.org/search/?query=Bingran+Li&searchtype=author' },
]
</script>

<template>
  <footer class="site-footer">
    <div class="site-footer-inner">
      <div class="left">
        <a class="wordmark" :href="withBase('/')">Bingran Li<span class="snake-mark" aria-hidden="true"></span></a>
        <span>Ithaca, NY</span>
        <span>© {{ year }} Bingran Li</span>
      </div>
      <nav class="right" aria-label="Elsewhere">
        <a v-for="l in links" :key="l.text" :href="l.href"
           :target="l.href.startsWith('mailto') ? undefined : '_blank'" rel="noopener">{{ l.text }}</a>
      </nav>
    </div>
  </footer>
</template>

<style scoped>
.site-footer {
  position: relative;
  z-index: 1;
  margin-top: 48px;
  border-top: 1px solid var(--vp-c-divider);
  background: var(--vp-c-bg);
  font-family: var(--font-sans);
  font-size: 13px;
  color: var(--vp-c-text-3);
}
.site-footer-inner {
  display: flex;
  flex-wrap: wrap;
  align-items: center;
  justify-content: space-between;
  gap: 10px 24px;
  padding: 22px 32px;
}
.left,
.right {
  display: flex;
  flex-wrap: wrap;
  align-items: center;
  gap: 6px 20px;
}
.wordmark {
  display: inline-flex;
  align-items: center;
  font-family: var(--font-wordmark);
  font-size: 15px;
  font-weight: 700;
  color: var(--heading);
}
.wordmark .snake-mark {
  width: 25px;
  height: 14px;
  margin-left: 7px;
}
.right a {
  color: var(--vp-c-text-2);
  transition: color 0.2s;
}
.right a:hover {
  color: var(--vp-c-brand-1);
}
@media (max-width: 640px) {
  .site-footer-inner {
    padding: 20px 24px;
  }
}
</style>

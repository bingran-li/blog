<script setup lang="ts">
import { withBase } from 'vitepress'
</script>

<template>
  <div class="not-found">
    <img class="only-light" :src="withBase('/brand/snake-ink.svg')" alt="">
    <img class="only-dark" :src="withBase('/brand/snake-brush-dark.svg')" alt="">
    <p class="code">404</p>
    <h1>This page has shed its skin.</h1>
    <p class="cn">这一页已经蜕皮了。</p>
    <a class="home" :href="withBase('/')">Back to the homepage</a>
  </div>
</template>

<style scoped>
.not-found {
  max-width: 560px;
  margin: 0 auto;
  padding: 96px 24px 128px;
  text-align: center;
}
img {
  width: 260px;
  max-width: 70%;
}
.code {
  margin-top: 28px;
  font-family: var(--font-wordmark);
  font-size: 15px;
  font-weight: 700;
  letter-spacing: 0.2em;
  color: var(--gold);
}
h1 {
  margin-top: 8px;
  font-family: var(--font-serif);
  font-size: 28px;
  font-weight: 600;
  color: var(--heading);
}
.cn {
  margin-top: 6px;
  font-size: 16px;
  color: var(--vp-c-text-2);
}
.home {
  display: inline-block;
  margin-top: 28px;
  font-family: var(--font-sans);
  font-size: 14px;
  color: var(--vp-c-brand-1);
}
.home:hover {
  text-decoration: underline;
  text-underline-offset: 2px;
}
</style>

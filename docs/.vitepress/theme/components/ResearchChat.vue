<script setup lang="ts">
// Sakana AI has "Talk to our team"; this is the research version: a short call booked on
// Google Calendar's appointment page (it collects name, email and a note, then books the slot).
defineProps<{ screen?: boolean }>()
const BOOKING = 'https://calendar.app.google/dL8s3eCKUx8m6LFA7'
</script>

<template>
  <a class="research-chat" :class="{ screen }" :href="BOOKING" target="_blank" rel="noopener"
     title="30 minutes on reinforcement learning, continual learning or optimizers">
    Book a research chat
  </a>
</template>

<style scoped>
.research-chat {
  display: inline-flex;
  align-items: center;
  margin-left: 16px;
  padding: 0 12px;
  height: 30px;
  border-radius: 6px;
  background: var(--heading);
  color: var(--vp-c-bg);
  font-family: var(--font-serif);
  font-size: 13.5px;
  font-weight: 500;
  white-space: nowrap;
  transition: opacity 0.2s;
}
.research-chat:hover {
  opacity: 0.86;
}
/* desktop nav only; the mobile menu gets its own full-width copy */
@media (max-width: 767px) {
  .research-chat:not(.screen) {
    display: none;
  }
}
.research-chat.screen {
  display: flex;
  justify-content: center;
  margin: 24px 0 0;
  height: 40px;
}
</style>

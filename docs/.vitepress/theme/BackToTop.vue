<script setup>
import { onMounted, onUnmounted, ref } from 'vue'

const visible = ref(false)
const update = () => { visible.value = window.scrollY > 400 }
function backToTop() {
  const reducedMotion = window.matchMedia('(prefers-reduced-motion: reduce)').matches
  window.scrollTo({ top: 0, behavior: reducedMotion ? 'instant' : 'smooth' })
  const heading = document.querySelector('#VPContent h1')
  if (heading) {
    const previous = heading.getAttribute('tabindex')
    heading.setAttribute('tabindex', '-1')
    heading.focus({ preventScroll: true })
    heading.addEventListener('blur', () => {
      if (previous === null) heading.removeAttribute('tabindex')
      else heading.setAttribute('tabindex', previous)
    }, { once: true })
  }
}
onMounted(() => {
  update()
  window.addEventListener('scroll', update, { passive: true })
})
onUnmounted(() => window.removeEventListener('scroll', update))
</script>

<template>
  <button v-if="visible" class="back-to-top" type="button" @click="backToTop">Back to top</button>
</template>

<style scoped>
.back-to-top {
  position: fixed;
  right: max(20px, env(safe-area-inset-right));
  bottom: max(20px, env(safe-area-inset-bottom));
  z-index: 30;
  min-height: 44px;
  padding: 10px 16px;
  border: 1px solid #a64c36;
  border-radius: 24px;
  background: #a64c36;
  color: #fff;
  font-size: 14px;
  font-weight: 600;
  cursor: pointer;
  box-shadow: 0 3px 12px #203e5420;
}
.back-to-top:hover { background: #873b29; }
.back-to-top:focus-visible { outline: 3px solid #203e54; outline-offset: 3px; }
</style>

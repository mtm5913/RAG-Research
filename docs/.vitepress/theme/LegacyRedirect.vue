<script setup>
import { onMounted } from 'vue'
import { withBase } from 'vitepress'
const props = defineProps({ to: String, sections: { type: Object, default: () => ({}) } })
onMounted(() => {
  const fragment = decodeURIComponent(window.location.hash.slice(1))
  window.location.replace(withBase(props.sections[fragment] || props.to))
})
</script>
<template><p class="redirect-note">This section moved. <a :href="withBase(to)">Continue to its new location</a>.</p></template>
<style scoped>.redirect-note{max-width:760px;margin:80px auto;padding:24px;font-size:16px}</style>

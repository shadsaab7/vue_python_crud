<template>
  <div class="stats-card">
    Total: {{ total }}
  </div>
</template>

<script setup>
defineProps({
  total: Number,
})
</script>

<style scoped>
.stats-card {
  background: #f3f3f3;
  display: inline-block;
  padding: 12px 20px;
  border-radius: 20px;
  font-weight: 600;
  margin-bottom: 20px;
}
</style>
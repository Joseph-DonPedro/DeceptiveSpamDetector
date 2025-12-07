<template>


      <main class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 mt-6"></main>


  <MessageModal />
</template>

<script setup lang="ts">
import HorizontalBar from '@/assets/Components/HorizontalBar.vue'
import MessageModal from '@/assets/Components/MessageModal.vue'
import VerticalNavBar from '@/assets/Components/VerticalNavBar.vue'
</script>

<style scoped>
/***** Tiny utility components my GODDDDD *****/
.btn {
  @apply inline-flex items-center justify-center px-4 py-2 rounded-2xl border shadow-sm text-sm font-medium transition disabled:opacity-50 disabled:cursor-not-allowed;
}
.btn-primary {
  @apply bg-gray-900 text-white border-gray-900 hover:bg-gray-800;
}
</style>

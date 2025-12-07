<script setup lang="ts">
import HorizontalBar from './assets/Components/HorizontalBar.vue'
import VerticalNavBar from './assets/Components/VerticalNavBar.vue'
import AI from './assets/utils/AI.vue';
import Addstorage from './Views/Storage/Addstorage.vue'
</script>

<template>
  <Addstorage />
  <section class="flex h-sceen bg-gray-900">
    <VerticalNavBar />
    <div class="min-h-screen bg-gray-100 text-gray-900 w-full rounded-l-3xl">
      <HorizontalBar />
      <div class="grid grid-cols-[75%_25%]">
        <div class="rounded-lg">
          <router-view />
        </div>

        <AI/>
      </div>
    </div>
  </section>
</template>

<style scoped></style>

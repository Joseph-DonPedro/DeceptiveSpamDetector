<template>
  <div
    class="transition-all duration-500"
    :class="open ? 'translate-x-0 opacity-100' : '-translate-x-[-0.8rem] opacity-0'"
  >
    <div
      class="border-l-2 h-[92vh] bg-white p-4 rounded-lg text-gray-950 flex flex-col bg-transparent shadow-[4px_0_8px_-4px_rgba(0,0,0,0.1)]"
    >
      <!-- Header -->
      <div class="text-sm font-semibold mb-3 flex justify-between">
        <div>Setup guide</div>
        <div class="cursor-pointer" @click="open = false">X</div>
      </div>

      <!-- Message Body -->
      <div class="flex-1 overflow-y-auto bg-gray-50 rounded-lg p-3 space-y-3">
        <div class="bg-white p-3 rounded-lg shadow-sm text-sm text-gray-800">
          Welcome! This is your setup guide chat area.
        </div>
        <div class="bg-blue-100 p-3 rounded-lg shadow-sm text-sm text-gray-900">
          Here you can receive instructions or ask questions.
        </div>
      </div>

      <!-- Chat Input -->
      <div class="mt-3">
        <div class="flex items-center gap-2 bg-white border rounded-lg px-3 py-2">
          <input type="text" placeholder="Type a message..." class="flex-1 outline-none text-sm" />
          <button class="px-3 py-1 bg-gray-950 hover:bg-gray-700 text-white text-sm rounded-lg">
            Send
          </button>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref } from 'vue'

const open = ref(false)

// simulate opening after component mounts
setTimeout(() => {
  open.value = true
}, 50)
</script>

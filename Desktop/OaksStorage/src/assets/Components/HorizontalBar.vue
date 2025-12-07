<template>
  <header class="sticky top-0 z-10">
    <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-2 flex items-center justify-between">
      <div class="flex items-center gap-3">
        <div class="fixed top-3" @click="router.back()"><img class="w-5" :src="backimg" /></div>

        <div>
          <h1 class="font-semibold text-gray-800/90 pl-7">
            Storage 1 <span class="text-sm text-gray-400">Rivers state • Nigeria</span>
          </h1>
          <p class="text-sm text-gray-500 pl-8">All items currently stored with Ownsvia</p>
        </div>
      </div>

      <div class="flex items-center gap-2">
        <div
          class="w-full flex items-center hover:bg-[#fffefe] shadow-md rounded cursor-pointer transition-all duration-300 p-1"
        >
          <Inbox class="w-4 h-4" />
          <span class="text-sm font-medium">Don-Pedro Joseph</span>
        </div>
        <button @click="openmodal">
          <img class="w-8" :src="userClose" />
        </button>
      </div>
    </div>
  </header>

  <!-- Profile -->
  <!-- Profile -->
  <!-- Profile -->

  <div
    class="fixed inset-0 z-40 Menumodal opacity-0 pointer-events-none transition-opacity duration-200"
    @click.self="closeModal"
  >
    <div
      class="absolute right-6 top-20 bg-white w-56 rounded-2xl shadow-lg border p-3 transform transition-all duration-200"
    >
      <ul class="space-y-1">
        <li class="px-3 py-2 rounded-xl hover:bg-gray-100 cursor-pointer transition">Profile</li>

        <li class="px-3 py-2 rounded-xl hover:bg-gray-100 cursor-pointer transition">
          Order history
        </li>
      </ul>
    </div>
  </div>
  <Addstorage />
</template>

<script setup lang="ts">
import userClose from '../../Assets/img/userclose.png'
import backimg from '../../Assets/img/back.png'
import { useRouter } from 'vue-router'
import Addstorage from '@/Views/Storage/Addstorage.vue'

const router = useRouter()
const openmodal = () => {
  document.querySelector('.Menumodal')?.classList.add('opacity-100')
  document.querySelector('.Menumodal')?.classList.add('pointer-events-auto')

  document.querySelector('.Menumodal')?.classList.remove('opacity-0')
  document.querySelector('.Menumodal')?.classList.remove('pointer-events-none')
}

const closeModal = () => {
  document.querySelector('.Menumodal')?.classList.remove('opacity-100')
  document.querySelector('.Menumodal')?.classList.remove('pointer-events-auto')

  document.querySelector('.Menumodal')?.classList.add('opacity-0')
  document.querySelector('.Menumodal')?.classList.add('pointer-events-none')
}
</script>

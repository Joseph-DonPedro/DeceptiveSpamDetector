<template>
  <main class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 mt-6">
    <div
      class="px-4 sm:px-6 py-6 sm:py-8 max-w-7xl mx-auto"
      v-if="filteredCollections && filteredCollections.length"
    >
      <!-- Responsive Grid -->
      <div
        class="grid grid-cols-1 xs:grid-cols-2 sm:grid-cols-2 md:grid-cols-3 lg:grid-cols-4 gap-5 sm:gap-6"
      >
        <div
          v-for="collection in filteredCollections"
          :key="collection.id"
          class="bg-white p-5 sm:p-6 rounded-2xl border border-gray-200 shadow-sm hover:shadow-md hover:-translate-y-1 transition cursor-pointer group"
        >
          <!-- Header -->
          <div class="flex items-center justify-between mb-4 sm:mb-5">
            <div class="flex items-center gap-3">
              <div
                class="p-3 rounded-xl bg-gray-100 text-gray-700 group-hover:bg-black group-hover:text-white transition"
              >
                <component :is="collection.icon" class="w-5 h-5"></component>
              </div>
              <h2 class="text-base sm:text-lg font-semibold group-hover:text-black transition">
                {{ collection.name }}
              </h2>
            </div>

            <span
              class="text-[10px] sm:text-xs px-2 py-1 rounded-full bg-gray-100 text-gray-600 group-hover:bg-black group-hover:text-white transition"
            >
              {{ collection.type }}
            </span>
          </div>

          <!-- Count -->
          <p class="text-gray-500 text-sm mb-4">{{ collection.count }} items</p>

          <!-- Divider -->
          <div class="border-t my-3"></div>

          <!-- Footer -->
          <div class="flex items-center justify-between">
            <span class="text-xs text-gray-400"> Updated {{ collection.updated }} </span>

            <button
              class="text-sm text-black font-medium hover:underline"
              @click="route.push('/Storage')"
            >
              View →
            </button>
          </div>
        </div>
      </div>
    </div>

    <div class="bg-white border rounded-2xl shadow-sm p-6" v-else>
      <div class="p-6 text-center">
        <Inbox class="w-10 h-10 mx-auto" />
        <h3 class="mt-3 text-lg font-medium">No items yet</h3>
        <p class="text-sm text-gray-500">
          When you deposit or receive items, they'll show up here.
        </p>
        <div class="mt-4 flex justify-center gap-2">
          <button class="btn btn-primary"><Inbox class="w-4 h-4 mr-2" />Make a Deposit</button>
          <button class="btn btn-outline" @click="openModalforAdd">
            <Package2 class="w-4 h-4 mr-2" />Buy Storage
          </button>
        </div>
      </div>
    </div>
  </main>

  <MessageModal />
</template>

<script setup lang="ts">
import MessageModal from '@/assets/Components/MessageModal.vue'
import { Inbox, Package2 } from 'lucide-vue-next'
import { ref, computed } from 'vue'
import { Search, Folder, Archive, Package, Layers } from 'lucide-vue-next'
import { useRouter } from 'vue-router'

const route = useRouter()
const search = ref('')

const collections = ref([
  { id: 1, name: 'Draft Products', count: 12, type: 'Drafts', icon: Folder, updated: '2 days ago' },
  { id: 2, name: 'Hidden Items', count: 8, type: 'Hidden', icon: Archive, updated: '1 day ago' },
  {
    id: 3,
    name: 'Electronics',
    count: 45,
    type: 'Category',
    icon: Package,
    updated: '3 hours ago',
  },
  { id: 4, name: 'Fashion', count: 23, type: 'Category', icon: Layers, updated: 'Just now' },
])

const filteredCollections = computed(() => {
  return collections.value.filter((c) => c.name.toLowerCase().includes(search.value.toLowerCase()))
})

const openModalforAdd = () => {
  document.querySelector('.addModal')?.classList.remove('opacity-0')
  document.querySelector('.addModal')?.classList.remove('pointer-events-none')

  document.querySelector('.addModal')?.classList.add('opacity-100')
  document.querySelector('.addModal')?.classList.add('pointer-events-auto')
}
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

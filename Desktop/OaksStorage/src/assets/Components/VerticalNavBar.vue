<template>
  <div
    class="hidden sm:flex md:flex flex-col h-screen md:w-[220px] lg:w-[300px] bg-gray-950 text-white"
  >
    <!-- Top: Logo -->
    <header
      class="flex items-center gap-3 px-4 py-4 cursor-pointer"
      @click="router.push({ name: 'Landingpage' })"
    >
      <div class="flex items-center justify-center w-9 h-9 rounded-xl bg-gray-400 text-gray-900">
        <Package class="w-5 h-5" />
      </div>
      <span class="text-xl font-bold tracking-wide">OwnsVia</span>
    </header>

    <button
      class="w-full flex items-center justify-between gap-3 px-6 py-8 border-y border-gray-400"
    >
      <span class="text-sm text-gray-200 font-medium"> Create Product</span>
      <Plus class="w-4 h-4" />
    </button>

    <!-- Middle: Nav items -->
    <nav class="flex-1 space-y-1 font-medium text-gray-300">
      <div v-for="nav in navItems" :key="nav.id">
        <!-- HEAD -->
        <button
          class="w-full flex items-center gap-3 px-2 py-2"
          @click="reUseableSlider(nav.id, nav)"
        >
          <component :is="nav.icon" class="w-4 h-4" />
          <span class="text-sm">{{ nav.label }}</span>
        </button>

        <!-- SUB NAV -->
        <div
          :id="nav.id"
          class="bg-gray-900 pl-2 transition-all duration-500 overflow-hidden opacity-0 pointer-events-none max-h-0"
        >
          <button
            v-for="item in nav.sub"
            :key="item.label"
            class="w-full flex items-center gap-3 px-2 py-2"
            @click="handleSubClick(item)"
          >
            <component :is="item.icon" class="w-4 h-4" />
            <span class="text-sm">{{ item.label }}</span>
          </button>
        </div>
      </div>
    </nav>

    <!-- Bottom: Secondary / account section -->
    <footer class="px-4 py-4 border-t border-gray-800 space-y-2">
      <button
        class="w-full flex items-center gap-3 px-3 py-2 rounded-lg hover:bg-gray-800 transition-colors"
      >
        <ArrowDownToDotIcon class="w-5 h-5" />
        <span class="text-sm font-medium">Settings</span>
      </button>

      <button
        class="w-full flex items-center gap-3 px-3 py-2 rounded-lg hover:bg-gray-800 transition-colors"
      >
        <ArrowDownToDotIcon class="w-5 h-5" />
        <span class="text-[0.84rem] font-medium">Logout</span>
      </button>
    </footer>
  </div>

  <!-- Modal -->
  <!-- Modal -->
  <!-- Modal -->
  <!-- Modal -->
</template>

<script setup lang="ts">
import { Package, Inbox, StoreIcon, ArrowDownToDotIcon, Plus } from 'lucide-vue-next'
import { ref } from 'vue'
import { useRouter } from 'vue-router'

const router = useRouter()

const openModalforAdd = () => {
  document.querySelector('.addModal')?.classList.remove('opacity-0')
  document.querySelector('.addModal')?.classList.remove('pointer-events-none')

  document.querySelector('.addModal')?.classList.add('opacity-100')
  document.querySelector('.addModal')?.classList.add('pointer-events-auto')
}

const closeModal = () => {
  document.querySelector('.Menumodal')?.classList.remove('opacity-100')
  document.querySelector('.Menumodal')?.classList.remove('pointer-events-auto')

  document.querySelector('.Menumodal')?.classList.add('opacity-0')
  document.querySelector('.Menumodal')?.classList.add('pointer-events-none')
}

const activeSlide = ref<string | null>(null)

const reUseableSlider = (navToSlide: string, item: object) => {
  const newEl = document.querySelector(`#${navToSlide}`)
  handleSubClick(item)
  // If something was open before → close it
  if (activeSlide.value && activeSlide.value !== navToSlide) {
    const oldEl = document.querySelector(`#${activeSlide.value}`)
    oldEl?.classList.remove('opacity-100', 'pointer-events-auto', 'max-h-[400px]')
    oldEl?.classList.add('opacity-0', 'pointer-events-none', 'max-h-0')
  }

  // If clicking the same nav → toggle close
  if (activeSlide.value === navToSlide) {
    newEl?.classList.remove('opacity-100', 'pointer-events-auto', 'max-h-[400px]')
    newEl?.classList.add('opacity-0', 'pointer-events-none', 'max-h-0')

    activeSlide.value = null
    return
  }

  // OPEN the new one
  newEl?.classList.remove('opacity-0', 'pointer-events-none', 'max-h-0')
  newEl?.classList.add('opacity-100', 'pointer-events-auto', 'max-h-[400px]')

  activeSlide.value = navToSlide
}

const navItems = [
  {
    id: 'storage-nav',
    label: 'Storage',
    route: { name: 'Items' },
    icon: 'StoreIcon',
    sub: [
      { label: 'Orders', icon: 'Inbox', action: null },
      { label: 'Storages', icon: 'StoreIcon', route: { name: 'Storages' } },
    ],
  },

  {
    id: 'products-nav',
    label: 'Products',
    route: { name: 'Products' },
    icon: 'PackageCheck',
    sub: [
      {
        label: 'Create Product',
        icon: 'Plus',
        route: { name: 'CreateProduct' },
      },
      { label: 'Live Products', icon: 'PackageSearch', route: { name: 'Live Products' } },
    ],
  },
]

const handleSubClick = (item: object) => {
  router.push(item.route)
}
</script>

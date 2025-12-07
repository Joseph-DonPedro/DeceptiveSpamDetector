<template>
  <div
    @click.self="closeModal"
    class="miniMessageModal items-center opacity-0 pointer-events-none fixed w-full h-full bg-gray-800/50 z-50 inset-0 flex justify-center transition-all duration-200 ease-in-out"
  >
    <div class="w-[90%] max-w-sm bg-white h-36 rounded">
      <div class="text-center flex flex-col justify-between p-2">
        <div class="space-y-2 pb-2">
          <div class="border-b-2 border-gray-500">Warning</div>
          <div class="line-clamp-2 h-12 text-sm">
            Changes will not be saved
            <p>Do you want to quite?</p>
          </div>
        </div>

        <div class="flex justify-between px-2">
          <button
            class="text-sm hover:shadow-md rounded p-2 shadow-gray-100 hover:shadow-red-200"
            @click="handleOk"
          >
            YES</button
          ><button
            class="text-sm hover:shadow-md rounded p-2 shadow-gray-100 hover:shadow-green-200"
            @click="handleCancel"
          >
            NO
          </button>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup lang="ts">
const handleOk = () => {
  closeModal()
}

const handleCancel = () => {
  closeModal()
}
const openMessageModal = () => {
  const modal = document.querySelector('.miniMessageModal')

  modal?.classList.add('opacity-100')
  modal?.classList.add('pointer-events-auto')

  modal?.classList.remove('opacity-0')
  modal?.classList.remove('pointer-events-none')
}

const closeModal = () => {
  const modal = document.querySelector('.miniMessageModal')
  modal?.classList.remove('opacity-100')
  modal?.classList.remove('pointer-events-auto')

  modal?.classList.add('opacity-0')
  modal?.classList.add('pointer-events-none')
}
</script>

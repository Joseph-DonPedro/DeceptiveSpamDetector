<template>
  <transition name="fade">
    <div v-if="action.open" class="fixed inset-0 z-30">
      <div class="absolute inset-0 bg-black/30" @click="closeAction"></div>
      <div
        class="absolute right-0 top-0 bottom-0 w-full sm:w-[480px] bg-white border-l shadow-xl p-6 overflow-y-auto"
      >
        <div class="flex items-start justify-between">
          <div>
            <h3 class="text-lg font-semibold">{{ actionTitle }}</h3>
            <p class="text-sm text-gray-500" v-if="action.item">For: {{ action.item.name }}</p>
          </div>
          <button class="icon-btn" @click="closeAction"><X class="w-5 h-5" /></button>
        </div>

        <form class="mt-5 space-y-4" @submit.prevent="submitAction">
          <div>
            <label class="label">From Location</label>
            <select class="select w-full" v-model="form.location">
              <option v-for="loc in locations" :key="loc" :value="loc">{{ loc }}</option>
            </select>
          </div>
          <div>
            <label class="label">Notes (optional)</label>
            <textarea
              class="textarea w-full"
              v-model="form.notes"
              rows="3"
              placeholder="Any special instructions"
            ></textarea>
          </div>
          <div v-if="action.type === 'deliver'">
            <label class="label">Delivery Address</label>
            <input
              class="input w-full"
              v-model="form.address"
              placeholder="e.g. 24 Isaac John St, Ikeja, Lagos"
            />
          </div>
          <div class="pt-2 flex items-center justify-end gap-2">
            <button type="button" class="btn btn-ghost" @click="closeAction">Cancel</button>
            <button type="submit" class="btn btn-primary">
              <Send class="w-4 h-4 mr-2" /> Submit Request
            </button>
          </div>
        </form>
      </div>
    </div>
  </transition>
</template>

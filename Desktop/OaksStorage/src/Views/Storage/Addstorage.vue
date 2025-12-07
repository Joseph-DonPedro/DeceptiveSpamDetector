<template>
  <!-- Trigger Button -->

  <!-- Modal -->
  <div
    class="fixed inset-0 flex items-center justify-center bg-black/50 z-50 addModal pointer-events-none opacity-0 duration-200 transition-all ease-in-out"
    @click.self="closemodal()"
  >
    <div class="bg-white rounded-2xl shadow-xl w-full max-w-2xl p-6">
      <!-- Header -->
      <div class="flex justify-between items-center mb-6">
        <h2 class="text-2xl font-semibold">Buy Storage</h2>
        <button class="text-gray-500 hover:text-gray-700 text-2xl">&times;</button>
      </div>

      <!-- Progress Bar -->
      <div class="flex items-center mb-8">
        <div v-for="(tab, index) in steps" :key="tab" class="flex-1 flex items-center">
          <div
            class="flex items-center justify-center w-8 h-8 rounded-full"
            :class="currentStep >= index ? 'bg-gray-800 text-white' : 'bg-gray-200 text-gray-600'"
          >
            {{ index + 1 }}
          </div>
          <div
            v-if="index < steps.length - 1"
            class="flex-1 h-1"
            :class="currentStep > index ? 'bg-gray-800' : 'bg-gray-200'"
          ></div>
        </div>
      </div>

      <!-- Step 1: Storage Type -->
      <div v-if="currentStep === 0" class="grid grid-cols-2 gap-4">
        <div>
          <label class="block font-medium mb-1">Storage Size</label>
          <select v-model="form.size" class="w-full border rounded-lg px-3 py-2">
            <option disabled value="">Choose size</option>
            <option value="small">Small(120 slots) $160</option>
            <option value="medium">Medium (480 slots ) $300</option>
            <option value="large">Large (1000 slots) $500</option>
          </select>
        </div>
        <div>
          <label class="block font-medium mb-1">Location</label>
          <select v-model="form.location" class="w-full border rounded-lg px-3 py-2">
            <option disabled value="">Choose location</option>
            <option value="lagos">Lagos $12</option>
            <option value="abuja">Abuja $6</option>
            <option value="portharcourt">Port Harcourt $ 2$</option>
          </select>
        </div>
      </div>

      <!-- Step 2: Payment -->
      <div v-if="currentStep === 1" class="space-y-4">
        <label class="block font-medium mb-2">Select Payment Method</label>
        <div class="grid grid-cols-3 gap-4">
          <div
            v-for="method in ['Card', 'Wallet', 'Bank Transfer']"
            :key="method"
            @click="form.paymentMethod = method.toLowerCase()"
            class="p-4 border rounded-lg text-center cursor-pointer hover:border-gray-800"
            :class="form.paymentMethod === method.toLowerCase() ? 'border-gray-800 bg-gray-80' : ''"
          >
            {{ method }}
          </div>
        </div>

        <div v-if="form.paymentMethod === 'wallet'">
          <div>Wallet: <span class="text-green-600">$300</span></div>
        </div>

        <div v-if="form.paymentMethod === 'card'" class="mt-4">
          <div class="max-w-md mx-auto bg-white p-6 rounded-2xl shadow-lg space-y-6">
            <!-- Header -->
            <h2 class="text-xl font-semibold text-gray-800">Credit Card Checkout</h2>

            <!-- Card Number -->
            <div>
              <label class="block text-sm text-gray-600 mb-1">Card Number</label>
              <input
                type="text"
                placeholder="1234 5678 9012 3456"
                class="w-full px-4 py-2 border rounded-lg focus:ring-2 focus:ring-indigo-500"
              />
            </div>

            <!-- Expiry + CVV -->
            <div class="grid grid-cols-2 gap-4">
              <div>
                <label class="block text-sm text-gray-600 mb-1">Expiry Date</label>
                <input
                  type="text"
                  placeholder="MM/YY"
                  class="w-full px-4 py-2 border rounded-lg focus:ring-2 focus:ring-indigo-500"
                />
              </div>
              <div>
                <label class="block text-sm text-gray-600 mb-1">CVV</label>
                <input
                  type="password"
                  placeholder="•••"
                  class="w-full px-4 py-2 border rounded-lg focus:ring-2 focus:ring-indigo-500"
                />
              </div>
            </div>

            <!-- Name -->
            <div>
              <label class="block text-sm text-gray-600 mb-1">Cardholder Name</label>
              <input
                type="text"
                placeholder="John Doe"
                class="w-full px-4 py-2 border rounded-lg focus:ring-2 focus:ring-indigo-500"
              />
            </div>

            <!-- Submit -->
            <button
              class="w-full bg-gray-800 text-white py-3 rounded-xl font-medium hover:bg-gray-700 transition"
            >
              Pay Now
            </button>
          </div>
        </div>
        <div v-if="form.paymentMethod === 'bank transfer'">
          <div class="max-w-md mx-auto bg-white p-6 rounded-2xl shadow-lg space-y-6">
            <!-- Header -->
            <h2 class="text-xl font-semibold text-gray-800">Bank Transfer</h2>
            <p class="text-sm text-gray-500">Send the exact amount to the account below:</p>

            <!-- Bank Name -->
            <div class="flex items-center justify-between bg-gray-50 px-4 py-2 rounded-lg">
              <div>
                <p class="text-xs text-gray-500">Bank Name</p>
                <p class="font-medium text-gray-800">First Bank Nigeria</p>
              </div>
              <button
                onclick="navigator.clipboard.writeText('First Bank Nigeria')"
                class="text-gray-500 hover:text-indigo-600"
              >
                <img class="w-6" :src="cliboradimg" alt="" />
              </button>
            </div>

            <!-- Account Number -->
            <div class="flex items-center justify-between bg-gray-50 px-4 py-2 rounded-lg">
              <div>
                <p class="text-xs text-gray-500">Account Number</p>
                <p class="font-medium text-gray-800">1234567890</p>
              </div>
              <button
                onclick="navigator.clipboard.writeText('1234567890')"
                class="text-gray-500 hover:text-indigo-600"
              >
                <img class="w-6" :src="cliboradimg" alt="" />
              </button>
            </div>

            <!-- Account Name -->
            <div class="flex items-center justify-between bg-gray-50 px-4 py-2 rounded-lg">
              <div>
                <p class="text-xs text-gray-500">Account Name</p>
                <p class="font-medium text-gray-800">John Doe Enterprises</p>
              </div>
              <button
                onclick="navigator.clipboard.writeText('John Doe Enterprises')"
                class="text-gray-500 hover:text-indigo-600"
              >
                <img class="w-6" :src="cliboradimg" alt="" />
              </button>
            </div>

            <!-- Note -->
            <p class="text-xs text-gray-500 text-center">
              After making payment, upload your receipt to confirm.
            </p>

            <!-- Confirm Button -->
            <button
              class="w-full bg-gray-800 text-white py-3 rounded-xl font-medium hover:bg-indigo-700 transition"
            >
              I Have Paid
            </button>
          </div>
        </div>
      </div>

      <!-- Step 3: Storage Setup -->
      <div v-if="currentStep === 2" class="space-y-6">
        <!-- Storage Name -->
        <div>
          <label class="block font-medium mb-1">Storage Name</label>
          <input
            v-model="form.storageName"
            type="text"
            placeholder="e.g. Pedro’s Storage"
            class="w-full border rounded-lg px-3 py-2"
          />
        </div>

        <!-- Collections -->
        <div>
          <label class="block font-medium mb-2">Collections</label>
          <div class="space-y-3">
            <div
              v-for="(collection, index) in form.collections"
              :key="index"
              class="flex items-center gap-2"
            >
              <input
                v-model="form.collections[index]"
                type="text"
                placeholder="Collection name"
                class="flex-1 border rounded-lg px-3 py-2"
              />
              <button
                type="button"
                @click="removeCollection(index)"
                class="px-3 py-2 bg-red-500 text-white rounded-lg hover:bg-red-600"
              >
                &times;
              </button>
            </div>
          </div>
          <button
            type="button"
            @click="addCollection"
            class="mt-3 w-full border-2 border-dashed border-gray-400 rounded-lg py-3 text-gray-600 hover:bg-gray-100"
          >
            + Add Collection
          </button>
        </div>
      </div>

      <!-- Footer -->
      <div class="flex justify-between mt-8">
        <button
          v-if="currentStep > 0"
          @click="prevStep"
          class="px-4 py-2 border rounded-lg hover:bg-gray-100"
        >
          Back
        </button>
        <button
          v-if="currentStep < steps.length - 1"
          @click="nextStep"
          class="ml-auto px-6 py-2 bg-gray-800 text-white rounded-lg hover:bg-gray-800"
        >
          Next
        </button>
        <button
          v-else
          @click="handleSubmit"
          class="ml-auto px-6 py-2 bg-gray-800 text-white rounded-lg hover:bg-green-800"
        >
          Confirm & Pay
        </button>
      </div>
    </div>
  </div>
</template>

<script setup lang="ts">
import { ref } from 'vue'
import cliboradimg from '../../Assets/img/copyimg.png'
const open = ref(false)
const currentStep = ref(0)
const steps = ['Storage Type', 'Payment', 'Storage Setup']

const form = ref({
  size: '',
  location: '',
  paymentMethod: '',
  cardNumber: '',
  storageName: '',
  collections: [''],
})

function nextStep() {
  if (currentStep.value < steps.length - 1) currentStep.value++
}
function prevStep() {
  if (currentStep.value > 0) currentStep.value--
}
function addCollection() {
  form.value.collections.push('')
}
function removeCollection(index: number) {
  form.value.collections.splice(index, 1)
}
function closeModal() {
  open.value = false
  currentStep.value = 0
  form.value = {
    size: '',
    location: '',
    paymentMethod: '',
    cardNumber: '',
    storageName: '',
    collections: [''],
  }
}
function handleSubmit() {
  console.log('Final Storage Order:', form.value)
  closeModal()
}

const closemodal = () => {
  document.querySelector('.addModal')?.classList.remove('opacity-100')
  document.querySelector('.addModal')?.classList.remove('pointer-events-auto')

  document.querySelector('.addModal')?.classList.add('opacity-0')
  document.querySelector('.addModal')?.classList.add('pointer-events-none')
}
</script>

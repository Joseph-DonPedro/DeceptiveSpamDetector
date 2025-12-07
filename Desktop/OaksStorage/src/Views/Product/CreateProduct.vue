<template>
  <div class=" overflow-y-auto h-[92vh] p-6 font-sans text-gray-900">
    <div class="max-w-5xl mx-auto">
      <header
        class="flex flex-col sm:flex-row justify-between items-start sm:items-center mb-6 gap-4"
      >
        <div class="flex items-center gap-4">
          <button
            class="p-2 border border-gray-300 rounded-md hover:bg-gray-100 text-gray-600 transition"
          >
            ←
          </button>
          <h1 class="text-xl font-bold text-gray-800">Add product</h1>
        </div>
        <div class="flex items-center gap-3">
          <button
            class="px-4 py-2 border border-gray-300 rounded-md text-sm font-medium bg-white hover:bg-gray-50 text-gray-700 transition"
          >
            Discard
          </button>
          <button
            class="px-4 py-2 rounded-md text-sm font-medium bg-gray-950 hover:bg-gray-800 text-white shadow-sm transition"
          >
            Save
          </button>
        </div>
      </header>

      <div class="grid grid-cols-1 lg:grid-cols-3 gap-6">
        <main class="lg:col-span-2 space-y-6">
          <section class="bg-white shadow-sm rounded-lg p-6">
            <div class="mb-4">
              <label for="title" class="block text-sm font-medium text-gray-700 mb-1">Title</label>
              <input
                type="text"
                id="title"
                placeholder="Short sleeve t-shirt"
                v-model="form.title"
                class="w-full px-3 py-2 border border-gray-300 rounded-md focus:outline-none focus:ring-2 focus:ring-[#008060] focus:border-transparent transition"
              />
            </div>
            <div>
              <label for="description" class="block text-sm font-medium text-gray-700 mb-1"
                >Description</label
              >
              <textarea
                id="description"
                rows="6"
                placeholder="Describe your product..."
                v-model="form.description"
                class="w-full px-3 py-2 border border-gray-300 rounded-md focus:outline-none focus:ring-2 focus:ring-[#008060] focus:border-transparent transition"
              ></textarea>
              <p class="mt-1 text-xs text-gray-500">
                Use this space to describe materials, sizing, and care instructions.
              </p>
            </div>
          </section>

          <section class="bg-white shadow-sm rounded-lg p-6">
            <h2 class="text-base font-semibold text-gray-800 mb-4">Media</h2>
            <div
              class="border-2 border-dashed border-gray-300 rounded-lg p-10 flex flex-col items-center justify-center bg-gray-50 hover:bg-gray-100 transition cursor-pointer"
            >
              <span class="text-2xl mb-2">📷</span>
              <div class="text-sm text-gray-600">
                <button class="text-[#008060] font-medium hover:underline">Add files</button>
                <span> or drop files to upload</span>
              </div>
            </div>
          </section>

          <section class="bg-white shadow-sm rounded-lg p-6">
            <h2 class="text-base font-semibold text-gray-800 mb-4">Pricing</h2>
            <div class="grid grid-cols-1 sm:grid-cols-2 gap-4 mb-6">
              <div>
                <label class="block text-sm font-medium text-gray-700 mb-1">Price</label>
                <div class="relative rounded-md shadow-sm">
                  <div class="absolute inset-y-0 left-0 pl-3 flex items-center pointer-events-none">
                    <span class="text-gray-500 sm:text-sm">$</span>
                  </div>
                  <input
                    type="number"
                    placeholder="0.00"
                    v-model="form.price"
                    class="w-full pl-7 pr-3 py-2 border border-gray-300 rounded-md focus:outline-none focus:ring-2 focus:ring-[#008060] focus:border-transparent"
                  />
                </div>
              </div>
              <div>
                <label class="block text-sm font-medium text-gray-700 mb-1">Compare-at price</label>
                <div class="relative rounded-md shadow-sm">
                  <div class="absolute inset-y-0 left-0 pl-3 flex items-center pointer-events-none">
                    <span class="text-gray-500 sm:text-sm">$</span>
                  </div>
                  <input
                    type="number"
                    placeholder="0.00"
                    v-model="form.comparePrice"
                    class="w-full pl-7 pr-3 py-2 border border-gray-300 rounded-md focus:outline-none focus:ring-2 focus:ring-[#008060] focus:border-transparent"
                  />
                </div>
                <p class="mt-1 text-xs text-gray-500">To show a sale (e.g. was $50, now $25).</p>
              </div>
            </div>

            <hr class="border-gray-200 mb-6" />

            <div class="flex flex-col sm:flex-row gap-4 items-start">
              <div class="flex-1 w-full">
                <label class="block text-sm font-medium text-gray-700 mb-1">Cost per item</label>
                <div class="relative rounded-md shadow-sm">
                  <div class="absolute inset-y-0 left-0 pl-3 flex items-center pointer-events-none">
                    <span class="text-gray-500 sm:text-sm">$</span>
                  </div>
                  <input
                    type="number"
                    placeholder="0.00"
                    v-model="form.costPerItem"
                    class="w-full pl-7 pr-3 py-2 border border-gray-300 rounded-md focus:outline-none focus:ring-2 focus:ring-[#008060] focus:border-transparent"
                  />
                </div>
                <p class="mt-1 text-xs text-gray-500">Customers won't see this.</p>
              </div>
              <div class="flex flex-col text-sm text-gray-600 pt-1 sm:pt-7 min-w-[120px]">
                <div class="flex justify-between sm:block">
                  <span class="block"
                    >Margin: <strong class="text-gray-900">{{ margin }}%</strong></span
                  >
                  <span class="block"
                    >Profit: <strong class="text-gray-900">${{ profit }}</strong></span
                  >
                </div>
              </div>
            </div>
          </section>

          <section class="bg-white shadow-sm rounded-lg p-6">
            <h2 class="text-base font-semibold text-gray-800 mb-4">Inventory</h2>
            <div class="grid grid-cols-1 sm:grid-cols-2 gap-4 mb-4">
              <div>
                <label class="block text-sm font-medium text-gray-700 mb-1"
                  >SKU (Stock Keeping Unit)</label
                >
                <input
                  type="text"
                  v-model="form.sku"
                  class="w-full px-3 py-2 border border-gray-300 rounded-md focus:outline-none focus:ring-2 focus:ring-[#008060] focus:border-transparent"
                />
              </div>
              <div>
                <label class="block text-sm font-medium text-gray-700 mb-1"
                  >Barcode (ISBN, UPC, GTIN)</label
                >
                <input
                  type="text"
                  v-model="form.barcode"
                  class="w-full px-3 py-2 border border-gray-300 rounded-md focus:outline-none focus:ring-2 focus:ring-[#008060] focus:border-transparent"
                />
              </div>
            </div>

            <div class="flex items-center mb-3">
              <input
                type="checkbox"
                id="trackQty"
                v-model="form.trackQuantity"
                class="h-4 w-4 text-[#008060] focus:ring-[#008060] border-gray-300 rounded cursor-pointer"
              />
              <label for="trackQty" class="ml-2 block text-sm text-gray-700 cursor-pointer"
                >Track quantity</label
              >
            </div>

            <div class="flex items-center mb-4">
              <input
                type="checkbox"
                id="continueSelling"
                v-model="form.continueSelling"
                class="h-4 w-4 text-[#008060] focus:ring-[#008060] border-gray-300 rounded cursor-pointer"
              />
              <label for="continueSelling" class="ml-2 block text-sm text-gray-700 cursor-pointer"
                >Continue selling when out of stock</label
              >
            </div>

            <div v-if="form.trackQuantity">
              <hr class="border-gray-200 my-4" />
              <div>
                <label class="block text-sm font-medium text-gray-700 mb-1"
                  >Quantity Available</label
                >
                <input
                  type="number"
                  v-model="form.quantity"
                  class="w-32 px-3 py-2 border border-gray-300 rounded-md focus:outline-none focus:ring-2 focus:ring-[#008060] focus:border-transparent"
                />
              </div>
            </div>
          </section>

          <section class="bg-white shadow-sm rounded-lg p-6">
            <h2 class="text-base font-semibold text-gray-800 mb-4">Shipping</h2>
            <div class="flex items-center mb-4">
              <input
                type="checkbox"
                id="physical"
                v-model="form.isPhysical"
                class="h-4 w-4 text-[#008060] focus:ring-[#008060] border-gray-300 rounded cursor-pointer"
              />
              <label for="physical" class="ml-2 block text-sm text-gray-700 cursor-pointer"
                >This is a physical product</label
              >
            </div>

            <div v-if="form.isPhysical" class="grid grid-cols-1 sm:grid-cols-2 gap-4">
              <div>
                <label class="block text-sm font-medium text-gray-700 mb-1">Weight</label>
                <div class="relative rounded-md shadow-sm">
                  <input
                    type="number"
                    placeholder="0.0"
                    v-model="form.weight"
                    class="w-full pr-10 pl-3 py-2 border border-gray-300 rounded-md focus:outline-none focus:ring-2 focus:ring-[#008060] focus:border-transparent"
                  />
                  <div
                    class="absolute inset-y-0 right-0 pr-3 flex items-center pointer-events-none"
                  >
                    <span class="text-gray-500 sm:text-sm">kg</span>
                  </div>
                </div>
              </div>
            </div>
          </section>

          <section class="bg-white shadow-sm rounded-lg p-6">
            <h2 class="text-base font-semibold text-gray-800 mb-4">Variants</h2>
            <div class="flex items-center mb-4">
              <input
                type="checkbox"
                id="hasVariants"
                v-model="form.hasVariants"
                class="h-4 w-4 text-[#008060] focus:ring-[#008060] border-gray-300 rounded cursor-pointer"
              />
              <label for="hasVariants" class="ml-2 block text-sm text-gray-700 cursor-pointer"
                >This product has options, like size or color</label
              >
            </div>

            <div v-if="form.hasVariants" class="border-t border-gray-200 pt-4 mt-4 space-y-4">
              <div>
                <label class="block text-sm font-medium text-gray-700 mb-1">Option Name</label>
                <select
                  v-model="form.variantOptionName"
                  class="w-full px-3 py-2 border border-gray-300 rounded-md focus:outline-none focus:ring-2 focus:ring-[#008060] focus:border-transparent"
                >
                  <option>Size</option>
                  <option>Color</option>
                  <option>Material</option>
                  <option>Style</option>
                </select>
              </div>
              <div>
                <label class="block text-sm font-medium text-gray-700 mb-1">Option Values</label>
                <input
                  type="text"
                  placeholder="Separate options with a comma (e.g. S, M, L)"
                  class="w-full px-3 py-2 border border-gray-300 rounded-md focus:outline-none focus:ring-2 focus:ring-[#008060] focus:border-transparent"
                />
              </div>
            </div>
          </section>
        </main>

        <aside class="space-y-6">
          <section class="bg-white shadow-sm rounded-lg p-6">
            <h2 class="text-base font-semibold text-gray-800 mb-4">Product Status</h2>
            <div class="mb-4">
              <select
                v-model="form.status"
                class="w-full px-3 py-2 border border-gray-300 rounded-md focus:outline-none focus:ring-2 focus:ring-[#008060] focus:border-transparent bg-white"
              >
                <option value="active">Active</option>
                <option value="draft">Draft</option>
              </select>
            </div>
            <p class="text-sm text-gray-500">
              This product will be
              <span
                :class="form.status === 'active' ? 'text-green-600 font-medium' : 'text-gray-500'"
                >{{ form.status === 'active' ? 'visible' : 'hidden' }}</span
              >
              on your store.
            </p>
          </section>

          <section class="bg-white shadow-sm rounded-lg p-6">
            <h2 class="text-base font-semibold text-gray-800 mb-4">Product Organization</h2>

            <div class="space-y-4">
              <div>
                <label class="block text-sm font-medium text-gray-700 mb-1">Product Category</label>
                <input
                  type="text"
                  placeholder="e.g. Apparel"
                  v-model="form.category"
                  class="w-full px-3 py-2 border border-gray-300 rounded-md focus:outline-none focus:ring-2 focus:ring-[#008060] focus:border-transparent"
                />
              </div>

              <div>
                <label class="block text-sm font-medium text-gray-700 mb-1">Product Type</label>
                <input
                  type="text"
                  placeholder="e.g. T-Shirt"
                  v-model="form.type"
                  class="w-full px-3 py-2 border border-gray-300 rounded-md focus:outline-none focus:ring-2 focus:ring-[#008060] focus:border-transparent"
                />
              </div>

              <div>
                <label class="block text-sm font-medium text-gray-700 mb-1">Vendor</label>
                <input
                  type="text"
                  placeholder="e.g. Nike"
                  v-model="form.vendor"
                  class="w-full px-3 py-2 border border-gray-300 rounded-md focus:outline-none focus:ring-2 focus:ring-[#008060] focus:border-transparent"
                />
              </div>

              <div>
                <label class="block text-sm font-medium text-gray-700 mb-1">Tags</label>
                <input
                  type="text"
                  placeholder="Vintage, Cotton, Summer"
                  v-model="form.tags"
                  class="w-full px-3 py-2 border border-gray-300 rounded-md focus:outline-none focus:ring-2 focus:ring-[#008060] focus:border-transparent"
                />
                <p class="mt-1 text-xs text-gray-500">Press Enter to add tags</p>
              </div>
            </div>
          </section>

          <section class="bg-white shadow-sm rounded-lg p-6 border-l-4 border-[#008060]">
            <h2 class="text-base font-semibold text-gray-800 mb-4">Marketing</h2>
            <div class="flex items-start">
              <input
                type="checkbox"
                id="includeFeed"
                v-model="form.includeInFeed"
                class="mt-1 h-4 w-4 text-[#008060] focus:ring-[#008060] border-gray-300 rounded cursor-pointer"
              />
              <label for="includeFeed" class="ml-2 block text-sm text-gray-700 cursor-pointer">
                Include in Google & Facebook Feed
                <p class="text-xs text-gray-500 mt-1">
                  Uncheck this if you don't want this product synced to ads.
                </p>
              </label>
            </div>
          </section>
        </aside>
      </div>
    </div>
  </div>
</template>

<script setup lang="ts">
import { ref, computed } from 'vue'

const form = ref({
  title: '',
  description: '',
  price: null,
  comparePrice: null,
  costPerItem: null,
  sku: '',
  barcode: '',
  trackQuantity: true,
  continueSelling: false,
  quantity: 0,
  isPhysical: true,
  weight: 0,
  hasVariants: false,
  variantOptionName: 'Size',
  status: 'active',
  category: '',
  type: '',
  vendor: '',
  tags: '',
  includeInFeed: true,
})

const profit = computed(() => {
  if (!form.value.price || !form.value.costPerItem) return '0.00'
  return (form.value.price - form.value.costPerItem).toFixed(2)
})

const margin = computed(() => {
  if (!form.value.price || !form.value.costPerItem) return '0'
  const p = form.value.price
  const c = form.value.costPerItem
  return (((p - c) / p) * 100).toFixed(0)
})
</script>

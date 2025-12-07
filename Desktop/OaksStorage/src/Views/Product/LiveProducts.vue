<template>
  <section class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 pt-14">
    <div class="flex flex-col lg:flex-row lg:items-center gap-3">
      <div class="flex-1 flex items-center gap-2">
        <div class="relative flex-1">
          <Search class="w-4 h-4 absolute left-3 top-1/2 -translate-y-1/2 text-gray-400" />
          <input type="text" placeholder="Search name, SKU, tag…" class="input w-full" />
        </div>
      </div>

      <div class="flex items-center space-x-2 flex-wrap">
        <select class="select">
          <option>All Status</option>
          <option>Stored</option>
          <option>Pending</option>
        </select>

        <select class="select">
          <option>All Collection</option>
          <option>Warehouse A</option>
          <option>Freezer B</option>
        </select>

        <select class="select">
          <option>Most Recent</option>
          <option>Name A–Z</option>
          <option>Highest Value</option>
          <option>Oldest</option>
        </select>
      </div>
    </div>

    <!-- Bulk actions (static example) -->
    <div
      class="mt-4 bg-white border rounded-2xl p-3 flex items-center justify-between shadow-sm"
      v-if="false"
    >
      <div class="flex items-center gap-3 text-sm">
        <Checkbox />
        <span class="text-gray-600">Selected 2 items</span>
        <span class="hidden sm:inline text-gray-300">•</span>

        <span class="hidden sm:flex items-center gap-1 text-gray-500">
          <Tag class="w-4 h-4" /> Tag
        </span>

        <span class="hidden sm:flex items-center gap-1 text-gray-500">
          <ArrowLeftRight class="w-4 h-4" /> Transfer
        </span>

        <span class="hidden sm:flex items-center gap-1 text-gray-500">
          <Truck class="w-4 h-4" /> Deliver
        </span>
      </div>

      <div class="flex items-center gap-2">
        <button class="btn btn-outline"><X class="w-4 h-4 mr-2" />Clear</button>
        <button class="btn btn-primary"><Truck class="w-4 h-4 mr-2" />Deliver Selected</button>
      </div>
    </div>
  </section>

  <!-- CONTENT -->
  <main class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 mt-6">
    <!-- Example if empty -->
    <!-- Remove if you want only table -->
    <div class="empty-card" v-if="false">
      <div class="p-6 text-center">
        <Inbox class="w-10 h-10 mx-auto" />
        <h3 class="mt-3 text-lg font-medium">No items yet</h3>
        <p class="text-sm text-gray-500">
          When you deposit or receive items, they'll show up here.
        </p>
        <div class="mt-4 flex justify-center gap-2">
          <button class="btn btn-primary"><Inbox class="w-4 h-4 mr-2" />Make a Deposit</button>
          <button class="btn btn-outline"><Package2 class="w-4 h-4 mr-2" />Buy Storage</button>
        </div>
      </div>
    </div>

    <!-- TABLE -->
    <div class="bg-white border rounded-2xl shadow-sm overflow-x-auto max-h-[75vh] md:max-h-[80vh]">
      <table class="min-w-[700px] w-full text-sm text-gray-700 border-collapse">
        <thead class="bg-gray-50 sticky top-0 z-10">
          <tr class="text-left text-gray-600">
            <th class="p-3 w-12">
              <Checkbox />
            </th>
            <th class="p-3">Item</th>
            <th class="p-3">Location</th>
            <th class="p-3">Stored</th>
            <th class="p-3 text-right">Est. Value</th>
            <th class="p-3">Actions</th>
          </tr>
        </thead>

        <tbody>
          <!-- STATIC ROW 1 -->
          <tr class="border-t hover:bg-gray-50/60 transition-colors">
            <td class="p-3">
              <input type="checkbox" class="select-row" />
            </td>

            <td class="p-3">
              <div class="flex items-center gap-3">
                <img
                  src="https://via.placeholder.com/60"
                  class="w-10 h-10 rounded-lg object-cover"
                  alt="Item"
                />
                <div class="min-w-0">
                  <div class="font-medium leading-tight truncate">Example Item</div>
                  <div class="text-xs text-gray-500 truncate">SKU: SK12345</div>
                </div>
              </div>
            </td>

            <td class="p-3 truncate">Warehouse A</td>
            <td class="p-3 whitespace-nowrap">2 days ago</td>

            <td class="p-3 text-right font-semibold whitespace-nowrap">$350.00</td>

            <td class="p-3">
              <div class="flex flex-wrap gap-1.5">
                <button class="btn btn-ghost btn-xs">Deliver</button>
                <button class="btn btn-ghost btn-xs">Transfer</button>
                <button class="font-bold">-</button>
              </div>
            </td>
          </tr>

          <!-- STATIC ROW 2 -->
          <tr class="border-t hover:bg-gray-50/60 transition-colors">
            <td class="p-3"><input type="checkbox" class="select-row" /></td>

            <td class="p-3">
              <div class="flex items-center gap-3">
                <img
                  src="https://via.placeholder.com/60"
                  class="w-10 h-10 rounded-lg object-cover"
                  alt="Item"
                />
                <div class="min-w-0">
                  <div class="font-medium truncate">Another Item</div>
                  <div class="text-xs text-gray-500 truncate">SKU: SK98765</div>
                </div>
              </div>
            </td>

            <td class="p-3 truncate">Freezer B</td>
            <td class="p-3">5 hours ago</td>
            <td class="p-3 text-right font-semibold">$120.00</td>

            <td class="p-3">
              <div class="flex flex-wrap gap-1.5">
                <button class="btn btn-ghost btn-xs">Deliver</button>
                <button class="btn btn-ghost btn-xs">Transfer</button>
                <button class="font-bold">-</button>
              </div>
            </td>
          </tr>
        </tbody>
      </table>
    </div>

    <!-- PAGINATION (STATIC) -->
    <div class="flex items-center justify-between mt-6">
      <p class="text-sm text-gray-600">
        Showing <span class="font-medium">1</span> – <span class="font-medium">2</span> of
        <span class="font-medium">20</span>
      </p>

      <div class="flex items-center gap-2">
        <button class="btn btn-outline"><ChevronLeft class="w-4 h-4" /> Prev</button>

        <select class="select">
          <option>8 / page</option>
          <option>24 / page</option>
          <option>48 / page</option>
        </select>

        <button class="btn btn-outline">Next <ChevronRight class="w-4 h-4 ml-2" /></button>
      </div>
    </div>
  </main>
</template>

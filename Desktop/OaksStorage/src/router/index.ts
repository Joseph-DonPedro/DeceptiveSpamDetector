import HomePage from '@/Views/LandingPage/HomePage.vue'
import CreateProduct from '@/Views/Product/CreateProduct.vue'
import LiveProducts from '@/Views/Product/LiveProducts.vue'
import Products from '@/Views/Product/Products.vue'
import MyStorage from '@/Views/Storage/MyStorage.vue'
import Storages from '@/Views/Storages/StorageList.vue'
import { createRouter, createWebHistory } from 'vue-router'

const routes = [
  { path: '/', component: HomePage, name: 'Landingpage' },
  { path: '/Storage', component: MyStorage, name: 'Items' },
  { path: '/Storages', component: Storages, name: 'Storages' },

  { path: '/Products', component: Products, name: 'Products' },
  { path: '/LiveProducts', component: LiveProducts, name: 'Live Products' },
  { path: '/CreateProduct', component: CreateProduct, name: 'CreateProduct' },

  { path: '/:pathMatch(.*)*', redirect: '/' },
]
const router = createRouter({
  history: createWebHistory(import.meta.env.BASE_URL),
  routes,
})

export default router

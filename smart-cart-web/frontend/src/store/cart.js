import { defineStore } from 'pinia';
import { ref, computed } from 'vue';

export const useCartStore = defineStore('cart', () => {
  const allProducts = ref([]);
  const cartItems = ref([]);
  const cartCount = computed(() => cartItems.value.length);

  function addProductByLocalId(productId) {
    const product = allProducts.value.find(p => p.id === Number(productId));

    if (product) {
      cartItems.value.push({
        ...product,
        quantity: 1
      });
    }
  }

  return { allProducts, cartItems, cartCount, addProductByLocalId };
});
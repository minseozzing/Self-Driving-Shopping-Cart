import { defineStore } from 'pinia';
import { ref, computed, watch } from 'vue';
import { getRecommendation } from '@/api/productApi';

export const useCartStore = defineStore('cart', () => {
  const allProducts = ref([]);
  const cartItems = ref([]);
  const cartCount = computed(() => cartItems.value.length);
  const recommendedProduct = ref(null);
  const isLoadingRecommendation = ref(false);

  function addProductByLocalId(productId) {
    const product = allProducts.value.find(p => p.id === Number(productId));

    if (product) {
      cartItems.value.push({
        ...product,
        quantity: 1
      });
    }
  }

  const fetchRecommendation = async () => {
    isLoadingRecommendation.value = true;
    try {
      // product_id가 있으면 사용, 없으면 id 사용
      const productIds = cartItems.value.map(item => item.product_id || item.id);
      
      const data = await getRecommendation(productIds);
      recommendedProduct.value = data;
    } catch (error) {
      console.error('Recommendation fetch failed:', error);
      recommendedProduct.value = null; // 에러 시 초기화
    } finally {
      isLoadingRecommendation.value = false;
    }
  };

  // 장바구니 변경 감지 (즉시 실행 포함)
  watch(cartItems, () => {
    fetchRecommendation();
  }, { deep: true, immediate: true });

  return { allProducts, cartItems, cartCount, addProductByLocalId, recommendedProduct, isLoadingRecommendation, fetchRecommendation };
});
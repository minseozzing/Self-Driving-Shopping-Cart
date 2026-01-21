import { defineStore } from 'pinia';
import { ref, computed, watch } from 'vue';
import { getProducts, getRecommendation } from '@/api/productApi';

const initialProducts = [
  {
    id: 1,
    product_id: 101,
    product_name: 'Cola 1.5L',
    name: 'Cola 1.5L',
    price: 3200,
    image_url: '',
    location: { location_code: 'A1', pos_x: 1, pos_y: 1 }
  },
  {
    id: 2,
    product_id: 102,
    product_name: 'Water 2L',
    name: 'Water 2L',
    price: 1000,
    image_url: '',
    location: { location_code: 'A2', pos_x: 2, pos_y: 1 }
  },
  {
    id: 3,
    product_id: 103,
    product_name: 'Instant Ramen',
    name: 'Instant Ramen',
    price: 1200,
    image_url: '',
    location: { location_code: 'B1', pos_x: 1, pos_y: 2 }
  },
  {
    id: 4,
    product_id: 104,
    product_name: 'Curry 3-Minute',
    name: 'Curry 3-Minute',
    price: 2000,
    image_url: '',
    location: { location_code: 'B2', pos_x: 2, pos_y: 2 }
  }
];

export const useCartStore = defineStore('cart', () => {
  const allProducts = ref(initialProducts);
  const cartItems = ref([]);
  const cartCount = computed(() => cartItems.value.length);
  const recommendedProduct = ref(null);
  const isLoadingRecommendation = ref(false);

  const loadAllProducts = async () => {
    try {
      const data = await getProducts();
      const products = data?.products || data || [];
      if (Array.isArray(products) && products.length > 0) {
        allProducts.value = products;
      }
    } catch (error) {
      console.error('Product list fetch failed:', error);
    }
  };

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

  return { allProducts, cartItems, cartCount, addProductByLocalId, recommendedProduct, isLoadingRecommendation, fetchRecommendation, loadAllProducts };
});

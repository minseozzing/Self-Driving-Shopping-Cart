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
      // 파라미터 없이 호출하여 전체 목록 가져오기
      const data = await getProducts({});
      const products = data?.products || data || [];

      if (Array.isArray(products) && products.length > 0) {
        allProducts.value = products;
        console.log(`[CartStore] Loaded ${products.length} products.`);
        preloadImages();
      }
    } catch (error) {
      console.error('Product list fetch failed:', error);
    }
  };

  const preloadImages = () => {
    if (allProducts.value.length === 0) return;
    const baseUrl = import.meta.env.VITE_API_URL.replace(/\/api\/?$/, '');

    allProducts.value.forEach(product => {
      if (product.image_url) {
        const img = new Image();
        let path = product.image_url.replace(/^\/?static\//, '');
        // DB에 이미 .webp로 저장되어 있다고 가정
        img.src = `${baseUrl}/static/images/${path}`;
      }
    });
  };

  // 프론트엔드 필터링 (검색어, 카테고리)
  const getFilteredProducts = (categoryId, keyword) => {
    let result = allProducts.value;

    if (keyword) {
      const lowerKw = keyword.toLowerCase();
      result = result.filter(p =>
        p.product_name.toLowerCase().includes(lowerKw) ||
        (p.description && p.description.toLowerCase().includes(lowerKw))
      );
    } else if (categoryId && categoryId !== 0) {
      result = result.filter(p => p.category_id === categoryId);
    }
    return result;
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

  return { allProducts, cartItems, cartCount, addProductByLocalId, recommendedProduct, isLoadingRecommendation, fetchRecommendation, loadAllProducts, getFilteredProducts };
});

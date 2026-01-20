import { defineStore } from 'pinia';
import { ref, computed } from 'vue';

export const useCartStore = defineStore('cart', () => {
  // 1. ProductListView에 있던 데이터를 여기로 옮깁니다.
  const allProducts = ref([
    { id: 1, category_id: 1, name: '무선 헤드폰', price: 199000, image_url: '' },
    { id: 2, category_id: 1, name: '스마트 워치', price: 249000, image_url: '' },
    { id: 3, category_id: 4, name: '스포츠 스니커즈', price: 89000, image_url: '' },
    { id: 4, category_id: 2, name: '유기농 바나나', price: 4900, image_url: '' },
    { id: 5, category_id: 4, name: '신선한 우유 1L', price: 2800, image_url: '' },
    { id: 6, category_id: 6, name: '크리넥스 휴지', price: 18000, image_url: '' },
  ]);

  const cartItems = ref([]);
  const cartCount = computed(() => cartItems.value.length);

  // 2. 로컬 데이터에서 ID를 찾아 장바구니에 추가하는 함수
  function addProductByLocalId(productId) {
    // RFID에서 읽은 값은 문자열일 수 있으므로 숫자형으로 변환하여 비교
    const product = allProducts.value.find(p => p.id === Number(productId));

    if (product) {
      cartItems.value.push({
        ...product,
        quantity: 1
      });
      console.log(`로컬 데이터에서 찾음: ${product.name} 추가 완료`);
    } else {
      console.warn(`ID ${productId}에 해당하는 상품이 로컬 데이터에 없습니다.`);
    }
  }

  return { allProducts, cartItems, cartCount, addProductByLocalId };
});
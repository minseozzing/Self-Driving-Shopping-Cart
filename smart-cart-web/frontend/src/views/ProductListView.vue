<template>
  <v-app class="kiosk-app">
    <div class="d-flex flex-column fill-height bg-grey-lighten-5">
      
      <header class="d-flex align-center px-6 py-2 bg-white elevation-1 z-index-10" style="height: 13vh; flex-shrink: 0;">
        <div class="font-weight-bold mr-4 text-no-wrap" style="font-size: 3.5vh; min-width: 10vw;">
          마트 이름
        </div>

        <div class="d-flex flex-grow-1 align-center mx-2" style="max-width: 70vw;">
          <div class="position-relative flex-grow-1">
            <v-text-field
              ref="searchInput"
              v-model="searchQuery"
              placeholder="상품 이름을 입력하세요"
              variant="solo"
              bg-color="#F3F4F6"
              flat
              hide-details
              rounded="xl"
              class="search-input"
              prepend-inner-icon="mdi-magnify"
              density="compact"
              style="font-size: 2.2vh;"
              @focus="showSearchKeyboard = true"
              @keyup.enter="searchProducts"
            >
            </v-text-field>
          </div>
          <v-btn
            color="#111827"
            class="ml-2 text-white font-weight-bold rounded-xl"
            style="height: 6vh; width: 9vw; font-size: 2vh;"
            elevation="0"
            @click="searchProducts"
          >
            검색
          </v-btn>
        </div>

        <div class="d-flex flex-column align-center ml-auto cursor-pointer" @click="goToCart">
          <v-badge :content="cartCount" color="red" offset-x="6" offset-y="6">
            <v-icon style="font-size: 4vh;" color="#111827">mdi-cart-outline</v-icon>
          </v-badge>
          <span class="font-weight-bold mt-1" style="font-size: 1.5vh;">장바구니</span>
        </div>
      </header>

      <div class="d-flex flex-grow-1 overflow-hidden">
        
        <aside class="bg-white border-e d-flex flex-column pa-3 overflow-y-auto hide-scrollbar" style="width: 22vw; flex-shrink: 0;">
          <v-list bg-color="transparent" class="d-flex flex-column w-100" density="compact">
            <v-list-item
              v-for="cat in categoryList"
              :key="cat.category_id"
              :value="cat.category_id"
              rounded="xl"
              class="mb-2"
              style="min-height: 6vh;"
              :class="selectedCategory === cat.category_id ? 'bg-grey-darken-4 text-white' : 'text-grey-darken-1'"
              @click="filterByCategory(cat.category_id)"
            >
              <v-list-item-title class="font-weight-bold ml-1 text-center" style="font-size: 2vh;">
                {{ cat.category_name }}
              </v-list-item-title>
            </v-list-item>
          </v-list>
        </aside>

        <main class="flex-grow-1 bg-grey-lighten-4 pa-4 overflow-y-auto hide-scrollbar">
          <div class="mx-auto d-flex flex-column" style="gap: 1.5vh;">
            
            <v-card
              v-for="product in productList"
              :key="product.product_id"
              flat
              class="d-flex align-center pa-3 rounded-xl border"
              style="height: 18vh;" 
            >
              <v-img
                :src="getImageUrl(product)"
                cover
                class="rounded-lg bg-grey-lighten-2 mr-4 flex-grow-0"
                style="width: 12vh; height: 12vh;"
              >
                <template v-slot:placeholder>
                  <div class="d-flex align-center justify-center fill-height">
                    <v-icon color="grey" style="font-size: 4vh;">mdi-image</v-icon>
                  </div>
                </template>
              </v-img>

              <div class="d-flex flex-column flex-grow-1 justify-center">
                <span class="font-weight-bold mb-1" style="font-size: 2.5vh;">{{ product.product_name }}</span>
                <span class="text-grey-darken-1" style="font-size: 2vh;">가격: {{ formatPrice(product.price) }}</span>
              </div>

              <v-btn
                icon
                color="#111827"
                class="text-white"
                style="width: 6vh; height: 6vh;"
                elevation="0"
                @click="moveRobotToProduct(product)"
              >
                <v-icon style="font-size: 3vh;">mdi-cart-arrow-down</v-icon>
              </v-btn>
            </v-card>

            <div v-if="productList.length === 0" class="text-center py-10 text-grey">
              <v-icon style="font-size: 8vh;" class="mb-2">mdi-store-search-outline</v-icon>
              <div style="font-size: 2.5vh;">검색된 상품이 없습니다.</div>
            </div>

          </div>
        </main>

    
        <aside class="bg-white border-s d-flex flex-column pa-4 overflow-y-auto hide-scrollbar position-relative" style="width: 28vw; flex-shrink: 0;">
          <div class="font-weight-bold d-flex align-center mb-4" style="font-size: 2.2vh;">
            <v-icon color="blue" class="mr-2" style="font-size: 3vh;">mdi-auto-awesome</v-icon>
            AI 추천 상품
          </div>

          <!-- 로딩 중일 때 -->
          <div v-if="cartStore.isLoadingRecommendation" class="text-center py-10 text-grey">
              <v-progress-circular indeterminate color="blue" class="mb-2"></v-progress-circular>
              <div style="font-size: 2vh;">AI 추천 중...</div>
          </div>

          <!-- 로딩 끝났고 추천 상품이 있을 때 -->
          <v-card v-else-if="cartStore.recommendedProduct" class="rounded-xl border elevation-0 mb-4 overflow-hidden d-flex flex-column" style="border-color: #E5E7EB !important; flex-grow: 1; max-height: 50vh;">
             <div class="d-flex align-center justify-center" style="height: 20vh; background-color: #EFF6FF;">
                <v-img 
                  v-if="getImageUrl(cartStore.recommendedProduct)" 
                  :src="getImageUrl(cartStore.recommendedProduct)" 
                  cover 
                  class="bg-grey-lighten-2"
                  style="width: 100%; height: 100%;"
                >
                    <template v-slot:placeholder>
                        <div class="d-flex align-center justify-center fill-height">
                             <v-icon style="font-size: 8vh;" color="#9CA3AF">mdi-package-variant</v-icon>
                        </div>
                    </template>
                </v-img>
                <v-icon v-else style="font-size: 8vh;" color="#9CA3AF">mdi-package-variant</v-icon>
             </div>
             
             <div class="pa-3 bg-white d-flex flex-column flex-grow-1 justify-space-between">
                <div>
                  <div class="font-weight-bold mb-1" style="font-size: 2.2vh;">{{ cartStore.recommendedProduct.product_name }}</div>
                  <div class="text-blue font-weight-bold mb-2" style="font-size: 2.8vh;">{{ formatPrice(cartStore.recommendedProduct.price) }}</div>
                </div>
                
                <v-btn
                  block
                  color="#F3F4F6"
                  class="text-black font-weight-bold rounded-lg"
                  style="height: 7vh; font-size: 2vh;"
                  elevation="0"
                  @click="addToCart(cartStore.recommendedProduct)"
                >
                  담으러가기
                </v-btn>
             </div>
          </v-card>

          <!-- 로딩 끝났는데 추천 상품이 없을 때 (에러 등) -->
          <div v-else class="text-center py-10 text-grey">
            <v-icon style="font-size: 8vh;" class="mb-2">mdi-robot-confused-outline</v-icon>
            <div style="font-size: 2vh;">추천 상품을 불러오지 못했습니다.</div>
          </div>
        </aside>

      </div>

      <virtual-keyboard
        :isActive="showSearchKeyboard"
        @input="handleSearchKeyboardInput"
        @done="showSearchKeyboard = false"
        @close="showSearchKeyboard = false"
      />

      <footer class="footer-section">
        <div class="footer-container">
          <v-btn class="footer-btn-follow" variant="outlined" @click="startFollowMode">
            <div class="footer-btn-content">
              <div class="footer-icon-wrapper">
                <v-img :src="iconToFollow" alt="Follow" class="footer-icon-follow"></v-img>
              </div>
              <div class="footer-text-follow">따라가기 모드</div>
            </div>
          </v-btn>

          <v-btn class="footer-btn-list" @click="finishShopping">
            <div class="footer-btn-content">
              <v-img :src="iconFinish" alt="Finish" class="footer-icon-list"></v-img>
              <div class="footer-text-list">쇼핑 종료</div>
            </div>
          </v-btn>
        </div>
      </footer>

    </div>
  </v-app>
</template>

<script setup>
import { ref, onMounted, watch } from 'vue';
import { useRouter } from 'vue-router';
import { useCartStore } from '@/store/cart';
import { getProducts, getCategories } from '@/api/productApi';
import VirtualKeyboard from '@/components/common/VirtualKeyboard.vue';

import iconToFollow from '@/assets/ToFollow.png';
import iconFinish from '@/assets/finish.png';

const router = useRouter();
const cartStore = useCartStore();

const searchQuery = ref('');
const selectedCategory = ref(0);
const showSearchKeyboard = ref(false);

const productList = ref([]);
const categoryList = ref([]);

const loadCategories = async () => {
  try {
    const data = await getCategories();
    categoryList.value = [{ category_id: 0, category_name: '전체 보기' }, ...data];
  } catch (error) {
    console.error(error);
  }
};

const loadProducts = async () => {
  try {
    const params = {};
    if (selectedCategory.value !== 0) {
      params.category_id = selectedCategory.value;
    }
    if (searchQuery.value) {
      params.keyword = searchQuery.value;
    }
    const data = await getProducts(params);
    productList.value = data.products || [];
  } catch (error) {
    console.error(error);
  }
};

const formatPrice = (price) => {
  return new Intl.NumberFormat('ko-KR').format(price) + '원';
};

const getImageUrl = (product) => {
  if (!product.image_url) return '';
  if (product.image_url.startsWith('http')) return product.image_url;
  
  const baseUrl = import.meta.env.VITE_API_URL.replace(/\/api\/?$/, '');
  let path = product.image_url;
  
  // 만약 DB 경로에 /static/이 포함되어 있다면 제거 (중복 방지)
  path = path.replace(/^\/?static\//, '');
  
  // 최종 경로 구성: /static/images/카테고리/파일명
  return `${baseUrl}/static/images/${path.startsWith('/') ? path.slice(1) : path}`;
};

const filterByCategory = (id) => {
  selectedCategory.value = id;
  loadProducts();
};

const goToCart = () => router.push({ name: 'cart' });

const handleSearchKeyboardInput = (key) => {
  if (key === 'Backspace') {
    searchQuery.value = searchQuery.value.slice(0, -1);
  } else if (key === 'Enter') {
    showSearchKeyboard.value = false;
    loadProducts();
  } else {
    searchQuery.value += key;
  }
};

const searchProducts = () => {
  loadProducts();
};

const moveRobotToProduct = (product) => {
  router.push({ name: 'guide' });
};

const addToCart = (product) => {
  cartStore.cartItems.push({ ...product, quantity: 1 });
  router.push({ name: 'guide' });
};

const startFollowMode = () => router.push({ name: 'follow' });
const finishShopping = () => router.push({ name: 'payment' });

onMounted(() => {
  loadCategories();
  loadProducts();
});
</script>

<style scoped>
.kiosk-app {
  font-family: 'Pretendard', -apple-system, BlinkMacSystemFont, system-ui, Roboto, sans-serif;
  /* 모바일/태블릿 드래그 방지 및 선택 방지 */
  user-select: none; 
}

/* 스크롤바 숨김 */
.hide-scrollbar::-webkit-scrollbar {
  display: none;
}
.hide-scrollbar {
  scrollbar-width: none;
  -ms-overflow-style: none;
}

/* 검색창 내부 패딩 및 폰트 사이즈 강제 조정 */
:deep(.v-field__input) {
  min-height: 6vh !important;
  padding-top: 0 !important;
  padding-bottom: 0 !important;
  display: flex;
  align-items: center;
}
/* Footer Navigation */
.footer-section {
  align-items: flex-start;
  background-color: #ffffff;
  border-top: 1px solid #f8fafc;
  display: flex;
  flex-direction: column;
  padding: 2.67vh 1.56vw;
  position: relative;
  width: 100%;
  flex-shrink: 0;
}

.footer-container {
  align-items: flex-start;
  align-self: stretch;
  display: flex;
  flex: 0 0 auto;
  gap: 1.56vw;
  justify-content: center;
  position: relative;
  width: 100%;
}

.footer-btn-follow {
  all: unset;
  align-items: center;
  border: 1px solid #e2e8f0 !important;
  border-radius: 16px !important;
  box-sizing: border-box;
  display: flex;
  justify-content: center;
  padding: 2.67vh 0px !important;
  min-height: 10.67vh;
  position: relative;
  width: 47.75vw;
  cursor: pointer;
  text-transform: none !important;
}

.footer-btn-content {
  display: flex;
  align-items: center;
  gap: 0.78vw;
}

.footer-icon-wrapper {
  align-items: flex-start;
  display: inline-flex;
  flex: 0 0 auto;
  flex-direction: column;
  position: relative;
}

.footer-icon-follow {
  height: 4vh !important;
  width: 2.34vw !important;
}

.footer-text-follow {
  color: #0f172a;
  font-size: 2.34vw;
  font-weight: 700;
  line-height: 5.33vh;
}

.footer-btn-list {
  all: unset;
  align-items: center;
  background-color: #111827 !important;
  border-radius: 16px !important;
  box-sizing: border-box;
  display: flex;
  justify-content: center;
  padding: 2.67vh 0px !important;
  min-height: 10.67vh;
  position: relative;
  width: 47.56vw;
  cursor: pointer;
  text-transform: none !important;
}

.footer-icon-list {
  height: 3.75vh !important;
  width: 2.2vw !important;
}

.footer-text-list {
  color: #ffffff;
  font-size: 2.34vw;
  font-weight: 700;
  line-height: 5.33vh;
}
</style>
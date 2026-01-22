<template>
  <v-app class="kiosk-app">
    <div class="d-flex flex-column fill-height bg-grey-lighten-5">

      <header class="d-flex align-center px-6 bg-white elevation-1 z-index-10" style="height: 12vh; flex-shrink: 0;">
        <div class="font-weight-bold mr-6 text-no-wrap" style="font-size: 3.8vh; min-width: 12vw; color: #111827;">
          마트 이름
        </div>

        <div class="d-flex flex-grow-1 align-center" style="max-width: 65vw;">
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
            @focus="showSearchKeyboard = true"
            @keyup.enter="searchProducts"
          ></v-text-field>
          <v-btn
            color="#111827"
            class="ml-3 text-white font-weight-bold rounded-xl"
            style="height: 7vh; width: 10vw; font-size: 2.5vh;"
            elevation="0"
            @click="searchProducts"
          >
            검색
          </v-btn>
        </div>

        <div class="d-flex flex-column align-center ml-auto cursor-pointer" @click="goToCart" style="min-width: 8vw;">
          <v-badge :content="cartStore.cartItems.length" color="red" offset-x="6" offset-y="6">
            <v-icon style="font-size: 4.5vh;" color="#111827">mdi-cart-outline</v-icon>
          </v-badge>
          <span class="font-weight-bold mt-1" style="font-size: 1.8vh;">장바구니</span>
        </div>
      </header>

      <div class="d-flex flex-grow-1 overflow-hidden">

        <aside class="bg-white border-e d-flex flex-column pa-3 overflow-y-auto hide-scrollbar" style="width: 20vw; flex-shrink: 0;">
          <v-list bg-color="transparent" class="pa-0" density="compact">
            <v-list-item
              v-for="cat in categoryList"
              :key="cat.category_id"
              rounded="xl"
              class="mb-2"
              style="min-height: 7vh;"
              :class="selectedCategory === cat.category_id ? 'bg-grey-darken-4 text-white' : 'text-grey-darken-1'"
              @click="filterByCategory(cat.category_id)"
            >
              <v-list-item-title class="font-weight-bold text-center" style="font-size: 2.2vh;">
                {{ cat.category_name }}
              </v-list-item-title>
            </v-list-item>
          </v-list>
        </aside>

        <main class="flex-grow-1 bg-grey-lighten-4 pa-4 overflow-y-auto hide-scrollbar d-flex flex-column">
          <div v-if="productList.length > 0" class="d-flex flex-column" style="gap: 1.5vh;">
            <v-card
              v-for="product in productList"
              :key="product.product_id"
              flat
              class="d-flex align-center pa-3 rounded-xl border"
              style="height: 16vh;"
            >
              <v-img
                :src="getImageUrl(product)"
                cover
                class="rounded-lg bg-grey-lighten-2 mr-4 flex-grow-0"
                style="width: 12vh; height: 12vh;"
                loading="lazy"
                transition="fade-transition"
              >
                <template v-slot:placeholder>
                  <div class="d-flex align-center justify-center fill-height bg-grey-lighten-3">
                    <v-progress-circular indeterminate color="grey-lighten-1" size="24"></v-progress-circular>
                  </div>
                </template>
              </v-img>

              <div class="d-flex flex-column flex-grow-1 justify-center">
                <span class="font-weight-bold mb-1" style="font-size: 2.8vh;">{{ product.product_name }}</span>
                <span class="text-grey-darken-1" style="font-size: 2.2vh;">{{ formatPrice(product.price) }}</span>
              </div>

              <v-btn
                icon
                color="#111827"
                class="text-white"
                style="width: 7vh; height: 7vh;"
                elevation="0"
                @click="moveRobotToProduct(product)"
              >
                <v-icon style="font-size: 3.5vh;">mdi-cart-arrow-down</v-icon>
              </v-btn>
            </v-card>

            <div ref="loadMoreTrigger" class="py-4 text-center" v-if="hasMoreData">
              <v-progress-circular indeterminate color="primary"></v-progress-circular>
            </div>
          </div>

          <div v-else class="flex-grow-1 d-flex flex-column align-center justify-center text-grey">
            <v-icon style="font-size: 10vh;" class="mb-4" color="grey-lighten-1">mdi-store-search-outline</v-icon>
            <div style="font-size: 3vh; font-weight: 500;">검색된 상품이 없습니다.</div>
          </div>
        </main>

        <aside class="bg-white border-s d-flex flex-column pa-4 overflow-y-auto hide-scrollbar position-relative" style="width: 28vw; flex-shrink: 0;">
          <div class="font-weight-bold d-flex align-center mb-4" style="font-size: 2.4vh; color: #1D4ED8;">
            <v-icon color="blue" class="mr-2" style="font-size: 3.2vh;">mdi-auto-awesome</v-icon>
            AI 추천 상품
          </div>

          <div v-if="cartStore.isLoadingRecommendation" class="flex-grow-1 d-flex flex-column align-center justify-center text-grey">
              <v-progress-circular indeterminate color="blue" class="mb-4" size="50"></v-progress-circular>
              <div style="font-size: 2.2vh;">AI 추천 중...</div>
          </div>

                    <v-card v-else-if="cartStore.recommendedProduct" class="rounded-xl border elevation-0 d-flex flex-column" style="border-color: #E5E7EB !important; height: auto; max-height: 48vh;">
                       <v-img
                          v-if="getImageUrl(cartStore.recommendedProduct)"
                          :src="getImageUrl(cartStore.recommendedProduct)"
                          height="20vh"
                          cover
                          class="bg-grey-lighten-2 rounded-t-xl"
                          transition="fade-transition"
                        >
                          <template v-slot:placeholder>
                            <div class="d-flex align-center justify-center fill-height" style="background-color: #EFF6FF;">
                              <v-icon style="font-size: 9vh;" color="#BFDBFE">mdi-package-variant</v-icon>
                            </div>
                          </template>
                       </v-img>
                       <div v-else class="d-flex align-center justify-center rounded-t-xl" style="height: 20vh; background-color: #EFF6FF;">
                          <v-icon style="font-size: 9vh;" color="#BFDBFE">mdi-package-variant</v-icon>
                       </div>

                       <div class="pa-4 bg-white d-flex flex-column">                <div class="mb-4">
                  <div class="font-weight-bold mb-1" style="font-size: 2.4vh; color: #374151;">{{ cartStore.recommendedProduct.product_name }}</div>
                  <div class="text-blue-darken-2 font-weight-bold" style="font-size: 3vh;">{{ formatPrice(cartStore.recommendedProduct.price) }}</div>
                </div>

                <v-btn
                  block
                  color="#111827"
                  class="text-white font-weight-bold rounded-lg"
                  style="height: 6.5vh; font-size: 2.2vh;"
                  elevation="0"
                  @click="addToCart(cartStore.recommendedProduct)"
                >
                  담으러 가기
                </v-btn>
             </div>
          </v-card>

          <div v-else class="flex-grow-1 d-flex flex-column align-center justify-center text-grey">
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
import { ref, onMounted, computed, watch } from 'vue';
import { useRouter } from 'vue-router';
import { useCartStore } from '@/store/cart';
import { useUserStore } from '@/store/user';
import { getCategories } from '@/api/productApi';
import VirtualKeyboard from '@/components/common/VirtualKeyboard.vue';
import iconToFollow from '@/assets/ToFollow.png';
import iconFinish from '@/assets/finish.png';
import { API_URL } from '@/config';
import socket from '@/api/socketApi';

const router = useRouter();
const cartStore = useCartStore();

const searchQuery = ref('');
const selectedCategory = ref(0);
const showSearchKeyboard = ref(false);
const categoryList = ref([]);

// API 호출 없이 스토어 데이터로 즉시 필터링 (Computed)
// cartStore의 allProducts가 업데이트되면 자동으로 반응함
const productList = computed(() => {
  return cartStore.getFilteredProducts(selectedCategory.value, searchQuery.value);
});

const loadCategories = async () => {
  try {
    const data = await getCategories();
    categoryList.value = [{ category_id: 0, category_name: '전체 보기' }, ...data];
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

  const baseUrl = API_URL.replace(/\/api\/?$/, '');
  let path = product.image_url.replace(/^\/?static\//, '');
  return `${baseUrl}/static/images/${path.startsWith('/') ? path.slice(1) : path}`;
};

const filterByCategory = (id) => {
  selectedCategory.value = id;
  searchQuery.value = ''; // 카테고리 선택 시 검색어 초기화
};

const goToCart = () => router.push({ name: 'cart' });

const handleSearchKeyboardInput = (key) => {
  if (key === 'Backspace') {
    searchQuery.value = searchQuery.value.slice(0, -1);
  } else if (key === 'Enter') {
    showSearchKeyboard.value = false;
    searchProducts(); // 검색 실행 로직 통합
  } else {
    searchQuery.value += key;
  }
};

const searchProducts = () => {
  if (searchQuery.value.trim()) {
    selectedCategory.value = 0; // 검색어 입력 시 카테고리를 '전체'로 변경
  }
  showSearchKeyboard.value = false;
};

const moveRobotToProduct = (product) => {
  const locationData = {
    tag: 'PRODUCT',
    pos_x: product.location?.pos_x || 0,
    pos_y: product.location?.pos_y || 0,
    location_code: product.location?.location_code || ''
  };
  socket.emit('update_location', locationData);

  router.push({
    name: 'guide',
    query: {
      from: 'products',
      name: product.product_name,
      code: product.location?.location_code || '',
      x: product.location?.pos_x || 0,
      y: product.location?.pos_y || 0
    }
  });
};

const addToCart = (product) => {
  cartStore.addProduct(product);

  const locationData = {
    tag: 'PRODUCT',
    pos_x: product.location?.pos_x || 0,
    pos_y: product.location?.pos_y || 0,
    location_code: product.location?.location_code || ''
  };
  socket.emit('update_location', locationData);

  router.push({
    name: 'guide',
    query: {
      from: 'products',
      name: product.product_name,
      code: product.location?.location_code || '',
      x: product.location?.pos_x || 0,
      y: product.location?.pos_y || 0
    }
  });
};

const startFollowMode = () => router.push({ name: 'follow' });
const finishShopping = () => router.push({ name: 'payment' });

onMounted(() => {
  loadCategories();
  // 데이터가 없으면 로드 (앱 시작 시 App.vue에서 로드 실패했을 경우 대비)
  if (cartStore.allProducts.length === 0) {
    cartStore.loadAllProducts();
  }
});
</script>



<style scoped>

.kiosk-app {
  font-family: 'Pretendard', sans-serif;
  user-select: none;
}

/* 검색창 폰트 및 높이 강제 조정 */
:deep(.v-text-field .v-field__input) {
  font-size: 2.8vh !important; /* 글씨 크기 확대 */
  min-height: 7vh !important;
  display: flex;
  align-items: center;
}

:deep(.v-field__prepend-inner .v-icon) {
  font-size: 3vh !important;
}
.hide-scrollbar::-webkit-scrollbar { display: none; }
.hide-scrollbar { scrollbar-width: none; }

/* Footer */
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
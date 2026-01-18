<template>
  <div class="kiosk-container">
    <!-- Header -->
    <header class="header-section">
      <div class="header-content">
        <div class="title-group">
          <img :src="iconCart" alt="Cart" class="header-icon" />
          <h1 class="page-title">장바구니</h1>
        </div>
      </div>
    </header>

    <!-- Main Body -->
    <main class="body-section">
      <!-- Left Column: Product List -->
      <section class="product-list-column">
        <div class="scroll-wrapper">
          <div v-for="item in cartItems" :key="item.id" class="product-card">
            <!-- Left Group: Image & Info -->
            <div class="card-left-group">
              <div class="product-img-box">
                <span class="img-placeholder-icon">📷</span>
              </div>
              
              <div class="product-info">
                <div class="product-name">{{ item.name }}</div>
                <div class="product-price">{{ formatPrice(item.price) }}원</div>
              </div>
            </div>

            <!-- Right Group: Quantity & Total -->
            <div class="card-right-group">
              <div class="qty-display">{{ item.quantity }}개</div>
              <div class="item-total-display">{{ formatPrice(item.price * item.quantity) }}원</div>
            </div>
          </div>
          
          <!-- Dummy items -->
          <div v-for="n in 3" :key="'dummy-'+n" class="product-card dummy">
             <div class="card-left-group">
               <div class="product-img-box"><span class="img-placeholder-icon">📷</span></div>
               <div class="product-info">
                 <div class="product-name">테스트 상품 {{ n }}</div>
                 <div class="product-price">1,000원</div>
               </div>
             </div>
             <div class="card-right-group">
               <div class="qty-display">1개</div>
               <div class="item-total-display">1,000원</div>
             </div>
          </div>
        </div>
      </section>

      <!-- Right Column: Payment Summary (Requested Layout) -->
      <aside class="payment-column">
        <div class="desktop-outer-wrapper">
          <div class="background-shadow">
            
            <!-- Row 1: Item Total -->
            <div class="summary-row row-item-price">
              <div class="text-wrapper-label">상품 금액</div>
              <div class="text-wrapper-value">{{ formatPrice(totalPrice) }} 원</div>
            </div>

            <!-- Row 2: Discount -->
            <div class="summary-row row-discount">
              <div class="text-wrapper-label">할인 금액</div>
              <div class="text-wrapper-discount">- 0 원</div>
            </div>

            <!-- Divider -->
            <div class="horizontal-border">
              <!-- Row 3: Final Total -->
              <div class="summary-row row-final">
                <div class="text-wrapper-label-sm">최종 결제 금액</div>
                <div class="paragraph-total">
                  <div class="element-total">{{ formatPrice(totalPrice) }}</div>
                  <div class="text-wrapper-unit">원</div>
                </div>
              </div>
            </div>

            <!-- Spacer for breathing room -->
            <div class="spacer-v"></div>

            <!-- Pay Button (Fixed 240x60) -->
            <button class="pay-btn-white" @click="goToPayment">
              <div class="btn-content">
                <img :src="iconToPurchase" alt="Pay" class="btn-icon-img" />
                <span class="text-wrapper-btn">결제하기</span>
              </div>
            </button>

            <!-- Footer Notice (Aligned to button start) -->
            <div class="container-footer-notice">
              <p class="p-notice">포인트 적립은 결제 완료 후 진행됩니다.</p>
            </div>
          </div>
        </div>
      </aside>
    </main>

    <!-- Footer Navigation -->
    <footer class="footer-section">
      <div class="footer-container">
        <button class="footer-btn-follow" @click="goToGuide">
          <div class="footer-icon-wrapper">
            <img :src="iconToFollow" alt="Follow" class="footer-icon-follow" />
          </div>
          <div class="footer-text-follow">따라가기 모드</div>
        </button>

        <button class="footer-btn-list" @click="goToProducts">
          <img :src="iconToList" alt="List" class="footer-icon-list" />
          <div class="footer-text-list">상품 목록</div>
        </button>
      </div>
    </footer>
  </div>
</template>

<script setup>
import { ref, computed } from 'vue';
import { useRouter } from 'vue-router';

// Icon Imports
import iconCart from '@/assets/Cart.png';
import iconToPurchase from '@/assets/ToPurchase.png';
import iconToFollow from '@/assets/ToFollow.png';
import iconToList from '@/assets/ToList.png';

const router = useRouter();

const cartItems = ref([
  { id: 1, name: '농심 새우깡', price: 1500, quantity: 2 },
  { id: 2, name: '삼다수 2L', price: 1000, quantity: 6 },
  { id: 3, name: '오뚜기 3분 카레', price: 2000, quantity: 3 },
  { id: 4, name: '코카콜라 1.5L', price: 3200, quantity: 1 },
]);

const totalPrice = computed(() => {
  return cartItems.value.reduce((sum, item) => sum + (item.price * item.quantity), 0) + 3000;
});

const formatPrice = (price) => price.toLocaleString();

const goBack = () => router.go(-1);
const goToPayment = () => {
  router.push('/payment'); // 결제 페이지로 이동
};
const goToGuide = () => router.push('/guide');
const goToProducts = () => router.push('/products');
</script>

<style scoped>
/* Reset & Base */
* {
  box-sizing: border-box;
}

.kiosk-container {
  width: 1024px;
  height: 600px;
  background-color: #ffffff;
  margin: 0 auto;
  display: flex;
  flex-direction: column;
  overflow: hidden;
  border: 1px solid #ddd;
  font-family: 'Inter', sans-serif;
}

/* Header */
.header-section {
  height: 64px;
  padding: 0 24px;
  display: flex;
  align-items: center;
  border-bottom: 1px solid #e0e0e0;
  flex-shrink: 0;
  background-color: #fff;
}

.header-content {
  display: flex;
  align-items: center;
  gap: 16px;
  width: 100%;
}

.title-group {
  display: flex;
  align-items: center;
  gap: 8px;
}

.header-icon {
  width: 36px;
  height: 44px;
  object-fit: contain;
}

.page-title {
  font-size: 22px;
  font-weight: 700;
  color: #111;
  margin: 0;
}

/* Main Body */
.body-section {
  flex: 1;
  display: flex;
  overflow: hidden;
  background-color: #f5f5f5;
}

/* Left Column: Product List */
.product-list-column {
  flex: 1;
  padding: 16px;
  display: flex;
  flex-direction: column;
  overflow: hidden;
}

.scroll-wrapper {
  flex: 1;
  overflow-y: auto;
  padding: 24px;
  display: flex;
  flex-direction: column;
  gap: 16px;
}

.scroll-wrapper::-webkit-scrollbar {
  width: 6px;
}
.scroll-wrapper::-webkit-scrollbar-thumb {
  background-color: #ccc;
  border-radius: 3px;
}

.product-card {
  background-color: #f9fafb;
  border-radius: 24px;
  height: 104px;
  padding: 24px;
  display: flex;
  align-items: center;
  justify-content: space-between;
}

.dummy { opacity: 0.6; }

.card-left-group {
  display: flex;
  align-items: center;
  gap: 24px;
}

.product-img-box {
  width: 80px;
  height: 80px;
  background-color: #e5e7eb;
  border-radius: 8px;
  display: flex;
  align-items: center;
  justify-content: center;
  flex-shrink: 0;
}

.img-placeholder-icon { font-size: 24px; color: #999; }

.product-info {
  display: flex;
  flex-direction: column;
  gap: 4px;
}

.product-name {
  font-size: 24px;
  font-weight: 600;
  color: #111827;
  line-height: 32px;
}

.product-price {
  font-size: 17.7px;
  font-weight: 400;
  color: #6b7280;
  line-height: 28px;
}

.card-right-group {
  display: flex;
  align-items: center;
  gap: 48px;
}

.qty-display {
  font-size: 20px;
  font-weight: 500;
  color: #4b5563;
  line-height: 28px;
}

.item-total-display {
  font-size: 22.1px;
  font-weight: 700;
  color: #111827;
  line-height: 32px;
  min-width: 128px;
  text-align: right;
}

/* Right Column: Requested Layout */
.payment-column {
  width: 300px;
  background-color: #e9f8fd;
  border-left: 1px solid #e0e0e0;
  display: flex;
  justify-content: center;
  align-items: center;
}

.desktop-outer-wrapper {
  display: flex;
  width: 280px;
  padding: 11px 10px 252px 10px;
  flex-direction: column;
  align-items: center;
  height: 100%;
}

.background-shadow {
  display: flex;
  width: 260px;
  height: auto;
  min-height: 280px; 
  padding: 20px 10px 10px 10px; /* Top 20, Right 10, Bottom 10, Left 10 */
  flex-direction: column;
  align-items: center; 
  background-color: #18181b;
  border-radius: 12px;
  box-shadow: 0px 25px 50px -12px #00000040;
  overflow: hidden;
  position: relative;
}

.summary-row {
  display: flex;
  justify-content: space-between;
  width: 240px; 
}

.row-item-price {
  height: 28px;
  margin-bottom: 8px;
}

.row-discount {
  height: 28px;
  margin-bottom: 16px;
}

.text-wrapper-label {
  color: #a1a1aa;
  font-size: 20px;
  font-weight: 400;
  line-height: 28px;
}

.text-wrapper-value {
  color: #ffffff;
  font-size: 18.9px;
  font-weight: 400;
  line-height: 28px;
}

.text-wrapper-discount {
  color: #f87171;
  font-size: 19.1px;
  font-weight: 400;
  line-height: 28px;
}

.horizontal-border {
  width: 240px;
  border-top: 1px solid #3f3f46;
  padding-top: 16px;
  margin-bottom: 20px;
  position: relative;
}

.row-final {
  width: 100%;
  display: flex;
  justify-content: space-between;
  align-items: flex-end;
}

.text-wrapper-label-sm {
  color: #a1a1aa;
  font-size: 18px;
  font-weight: 400;
  line-height: 28px;
}

.paragraph-total {
  display: flex;
  align-items: flex-end;
}

.element-total {
  color: #ffffff;
  font-size: 24px;
  font-weight: 700;
  letter-spacing: -1.2px;
}

.text-wrapper-unit {
  color: #ffffff;
  font-size: 20px;
  font-weight: 400;
  letter-spacing: -1.2px;
  line-height: 32px;
  margin-left: 2px;
}

.spacer-v {
  height: 8px;
}

.pay-btn-white {
  all: unset;
  background-color: #ffffff;
  border-radius: 12px;
  box-shadow: 0px 8px 10px -6px #0000001a, 0px 20px 25px -5px #0000001a;
  box-sizing: border-box;
  width: 240px;
  height: 60px;
  margin-bottom: 12px;
  cursor: pointer;
  display: flex;
  align-items: center;
  justify-content: center;
}

.btn-content {
  display: flex;
  align-items: center;
  gap: 12px;
}

.btn-icon-img {
  width: 28px;
  height: 28px;
  object-fit: contain;
}

.text-wrapper-btn {
  color: #000000;
  font-size: 20px;
  font-weight: 900;
  line-height: 32px;
}

.container-footer-notice {
  width: 240px;
  text-align: left;
}

.p-notice {
  color: #71717a;
  font-size: 12px;
  font-weight: 400;
  line-height: 20px;
  margin: 0;
}

/* Footer Navigation */
.footer-section {
  align-items: flex-start;
  background-color: #ffffff;
  border-top: 1px solid #f8fafc;
  display: flex;
  flex-direction: column;
  padding: 16px;
  position: relative;
  width: 1024px;
  flex-shrink: 0;
}

.footer-container {
  align-items: flex-start;
  align-self: stretch;
  display: flex;
  flex: 0 0 auto;
  gap: 16px;
  justify-content: center;
  position: relative;
  width: 100%;
}

.footer-btn-follow {
  all: unset;
  align-items: center;
  border: 1px solid #e2e8f0;
  border-radius: 16px;
  box-sizing: border-box;
  display: flex;
  gap: 8px;
  justify-content: center;
  padding: 16px 0px;
  position: relative;
  width: 489px;
  cursor: pointer;
}

.footer-icon-wrapper {
  align-items: flex-start;
  display: inline-flex;
  flex: 0 0 auto;
  flex-direction: column;
  position: relative;
}

.footer-icon-follow {
  height: 24px;
  width: 24px;
  object-fit: contain;
}

.footer-text-follow {
  color: #0f172a;
  font-size: 24px;
  font-weight: 700;
  line-height: 32px;
}

.footer-btn-list {
  all: unset;
  align-items: center;
  background-color: #111827;
  border-radius: 16px;
  box-sizing: border-box;
  display: flex;
  gap: 8px;
  justify-content: center;
  padding: 16.5px 0px 17.5px;
  position: relative;
  width: 487px;
  cursor: pointer;
}

.footer-icon-list {
  height: 22.5px;
  width: 22.5px;
  object-fit: contain;
}

.footer-text-list {
  color: #ffffff;
  font-size: 24px;
  font-weight: 700;
  line-height: 32px;
}
</style>
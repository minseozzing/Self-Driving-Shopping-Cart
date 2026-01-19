<template>
  <v-app>
    <div class="payment-page">
      <!-- Header Section -->
      <header class="header-section">
        <div class="header-container">
          <div class="store-name">SMART MART</div>
          <div class="header-actions">
            <button class="contrast-button">
              <v-img :src="iconContrast" alt="Contrast" class="action-icon"></v-img>
            </button>
            <div class="cart-info" @click="goToCart">
              <v-img :src="iconCart" alt="Cart" class="cart-icon-img"></v-img>
            </div>
          </div>
        </div>
      </header>

      <!-- Main Section -->
      <main class="main-section">
        <div class="main-container">
          <!-- 쿠폰 섹션 -->
          <div class="coupon-section">
            <div class="section-header">
              <div class="section-title">
                <v-img :src="iconCoupon" alt="Coupon" class="title-icon"></v-img>
                <span class="title-text">사용 가능한 쿠폰</span>
              </div>
              <div class="section-description">
                쿠폰을 선택하여 할인을 적용하세요.
              </div>
            </div>

            <!-- 쿠폰 리스트 -->
            <div class="coupon-scroll-wrapper">
              <div class="coupon-grid">
                <div 
                  v-for="(coupon, index) in coupons" 
                  :key="index"
                  class="coupon-item"
                  :class="{ selected: selectedCoupon === index }"
                  @click="selectCoupon(index)"
                >
                  <div class="coupon-radio">
                    <div class="radio-circle" :class="{ selected: selectedCoupon === index }"></div>
                  </div>
                  <div class="coupon-content">
                    <div class="coupon-name">{{ coupon.name }}</div>
                    <div class="coupon-condition">{{ coupon.condition }}</div>
                  </div>
                  <div class="coupon-discount">-{{ formatPrice(coupon.discount) }}원</div>
                </div>
              </div>
            </div>
          </div>

          <!-- 결제 방법 섹션 -->
          <div class="payment-methods">
            <div class="payment-button" :class="{ active: paymentMethod === 'card' }" @click="paymentMethod = 'card'">
              <div class="payment-icon-wrapper">
                <v-img :src="iconCreditCard" alt="Credit Card" class="payment-icon"></v-img>
              </div>
              <div class="payment-name">신용카드</div>
              <div class="payment-description">할부 및 일시불 결제</div>
            </div>

            <div class="payment-button" :class="{ active: paymentMethod === 'mobile' }" @click="paymentMethod = 'mobile'">
              <div class="payment-icon-wrapper">
                <v-img :src="iconMobile" alt="Mobile Pay" class="payment-icon"></v-img>
              </div>
              <div class="payment-name">모바일 페이</div>
              <div class="payment-description">카카오페이 / 네이버페이</div>
            </div>

            <div class="payment-button" :class="{ active: paymentMethod === 'point' }" @click="paymentMethod = 'point'">
              <div class="payment-icon-wrapper">
                <v-img :src="iconPoint" alt="Point" class="payment-icon"></v-img>
              </div>
              <div class="payment-name">포인트 결제</div>
              <div class="payment-description">멤버십 포인트 사용</div>
            </div>
          </div>
        </div>
      </main>

      <!-- 최종 금액 -->
      <div class="total-amount-section">
        <div class="total-label">최종 결제 금액</div>
        <div class="total-price">
          <span class="price-number">{{ formatPrice(finalPrice) }}</span>
          <span class="price-unit">원</span>
        </div>
      </div>

      <!-- Footer Navigation -->
      <footer class="footer-section">
        <div class="footer-container">
          <v-btn class="footer-btn-back" variant="outlined" @click="goBack">
            <div class="footer-icon-wrapper">
              <v-img :src="iconArrowBack" alt="Back" class="footer-icon"></v-img>
            </div>
            <div class="footer-text">이전으로 돌아가기</div>
          </v-btn>

          <v-btn class="footer-btn-cancel" @click="finishShopping">
            <v-img :src="iconFinish" alt="Finish" class="footer-icon"></v-img>
            <div class="footer-text">결제 및 쇼핑 종료</div>
          </v-btn>
        </div>
      </footer>
    </div>
  </v-app>
</template>

<script setup>
import { ref, computed } from 'vue';
import { useRouter } from 'vue-router';

// Icon Imports
import iconCart from '@/assets/Cart.png';
import iconContrast from '@/assets/contrast.png';
import iconCoupon from '@/assets/coupon.png';
import iconCreditCard from '@/assets/credit_card_payment.png';
import iconMobile from '@/assets/mobile_payment.png';
import iconPoint from '@/assets/point_payment.png';
import iconArrowBack from '@/assets/arrow_back.png';
import iconFinish from '@/assets/finish.png';

const router = useRouter();

// State
const selectedCoupon = ref(0);
const paymentMethod = ref('card');
const totalItems = ref(5);
const basePrice = ref(35000); // 예시 금액

const coupons = ref([
  {
    name: "첫 구매 5,000원 할인 쿠폰",
    condition: "30,000원 이상 구매 시 사용 가능",
    discount: 5000
  },
  {
    name: "주말 한정 10% 할인 쿠폰",
    condition: "최대 3,000원 할인",
    discount: 3000
  },
  {
    name: "신규 회원 환영 쿠폰",
    condition: "전 상품 사용 가능",
    discount: 2000
  }
]);

// Computed
const finalPrice = computed(() => {
  const discount = coupons.value[selectedCoupon.value]?.discount || 0;
  return basePrice.value - discount;
});

// Methods
const formatPrice = (price) => price.toLocaleString();

const selectCoupon = (index) => {
  selectedCoupon.value = index;
};

const goBack = () => {
  router.go(-1);
};

const finishShopping = () => {
  router.push('/finish');
};

const goToCart = () => {
  router.push('/cart');
};
</script>

<style scoped>
/* Reset & Base - 기존 1024x600 기준을 vw/vh로 변환 */
* {
  box-sizing: border-box;
}

.payment-page {
  width: 100%;
  height: 100vh;
  display: flex;
  flex-direction: column;
  background: linear-gradient(0deg, #f9fafb 0%, #f9fafb 100%);
  font-family: 'Inter', sans-serif;
  overflow: hidden;
  margin: 0 auto;
  border: 1px solid #ddd;
}

/* Header - 48px 기준 */
.header-section {
  background-color: #ffffff;
  padding: 2.67vh 3.13vw; /* 16px 32px / 600px & 1024px */
  border-bottom: 1px solid #e5e7eb;
  flex-shrink: 0;
}

.header-container {
  display: flex;
  justify-content: space-between;
  align-items: center;
}

.store-name {
  font-size: 1.95vw; /* 20px/1024px */
  font-weight: 700;
  color: #111827;
}

.header-actions {
  display: flex;
  align-items: center;
  gap: 1.95vw; /* 20px/1024px */
}

.contrast-button {
  background-color: transparent;
  border: none;
  cursor: pointer;
  padding: 0.67vh; /* 4px/600px */
}

.action-icon {
  width: 2.34vw !important; /* 24px/1024px */
  height: 4vh !important; /* 24px/600px */
}

.cart-info {
  display: flex;
  align-items: center;
  gap: 0.78vw; /* 8px/1024px */
  cursor: pointer;
}

.cart-icon-img {
  width: 2.93vw !important; /* 30px/1024px */
  height: 5vh !important; /* 30px/600px */
}

/* Main Section */
.main-section {
  flex: 1;
  padding: 4vh 3.13vw; /* 24px 32px / 600px & 1024px */
  overflow-y: auto;
}

.main-container {
  max-width: 93.75vw; /* 960px/1024px */
  margin: 0 auto;
}

/* Coupon Section */
.coupon-section {
  background-color: #ffffff;
  padding: 4vh 2.34vw; /* 24px / 600px & 1024px */
  border-radius: 1.17vw; /* 12px/1024px */
  margin-bottom: 4vh; /* 24px/600px */
  box-shadow: 0 1px 3px rgba(0, 0, 0, 0.1);
}

.section-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 3.33vh; /* 20px/600px */
  width: 100%;
}

.section-title {
  display: flex;
  align-items: center;
  gap: 0.78vw; /* 8px/1024px */
}

.title-icon {
  width: 2.34vw !important; /* 24px/1024px */
  height: 4vh !important; /* 24px/600px */
}

.title-text {
  font-size: 1.95vw; /* 20px/1024px */
  font-weight: 700;
  color: #0f172a;
  line-height: 4.67vh; /* 28px/600px */
}

.section-description {
  font-size: 1.37vw; /* 14px/1024px */
  font-weight: 300;
  color: #64748b;
  line-height: 3.33vh; /* 20px/600px */
  padding-left: 0;
}

.coupon-scroll-wrapper {
  max-height: 40vh; /* 240px/600px */
  overflow-y: auto;
  padding-right: 0.39vw; /* 4px/1024px */
}

.coupon-grid {
  display: grid;
  grid-template-columns: repeat(2, 1fr);
  gap: 1.56vw; /* 16px/1024px */
}

.coupon-item {
  display: flex;
  align-items: center;
  padding: 2.67vh 1.56vw; /* 16px / 600px & 1024px */
  border: 2px solid #e5e7eb;
  border-radius: 0.78vw; /* 8px/1024px */
  cursor: pointer;
  transition: all 0.2s;
  background-color: #ffffff;
}

.coupon-item:hover {
  background-color: #f9fafb;
}

.coupon-item.selected {
  border-color: #6366f1;
  background-color: #eef2ff;
}

.coupon-radio {
  margin-right: 1.17vw; /* 12px/1024px */
  flex-shrink: 0;
}

.radio-circle {
  width: 1.95vw; /* 20px/1024px */
  height: 3.33vh; /* 20px/600px */
  border: 2px solid #d1d5db;
  border-radius: 50%;
  position: relative;
  transition: all 0.2s;
}

.radio-circle.selected {
  border-color: #6366f1;
  background-color: #6366f1;
}

.radio-circle.selected::after {
  content: '';
  position: absolute;
  top: 50%;
  left: 50%;
  transform: translate(-50%, -50%);
  width: 0.78vw; /* 8px/1024px */
  height: 1.33vh; /* 8px/600px */
  background-color: #ffffff;
  border-radius: 50%;
}

.coupon-content {
  flex: 1;
}

.coupon-name {
  font-size: 1.37vw; /* 14px/1024px */
  font-weight: 600;
  color: #111827;
  margin-bottom: 0.67vh; /* 4px/600px */
}

.coupon-condition {
  font-size: 1.17vw; /* 12px/1024px */
  color: #6b7280;
}

.coupon-discount {
  font-size: 1.56vw; /* 16px/1024px */
  font-weight: 700;
  color: #dc2626;
  margin-left: 1.17vw; /* 12px/1024px */
  flex-shrink: 0;
}

/* Payment Methods */
.payment-methods {
  display: grid;
  grid-template-columns: repeat(3, 1fr);
  gap: 1.56vw; /* 16px/1024px */
}

.payment-button {
  display: flex;
  flex-direction: column;
  align-items: center;
  padding: 4vh 1.56vw; /* 24px 16px / 600px & 1024px */
  background-color: #ffffff;
  border: 2px solid #e5e7eb;
  border-radius: 1.17vw; /* 12px/1024px */
  cursor: pointer;
  transition: all 0.2s;
}

.payment-button:hover {
  background-color: #f9fafb;
  border-color: #d1d5db;
}

.payment-button.active {
  border-color: #6366f1;
  background-color: #eef2ff;
}

.payment-icon-wrapper {
  width: 7.81vw; /* 80px/1024px */
  height: 13.33vh; /* 80px/600px */
  background-color: #f3f4f6;
  border-radius: 50%;
  display: flex;
  align-items: center;
  justify-content: center;
  margin-bottom: 2vh; /* 12px/600px */
}

.payment-icon {
  width: 2.73vw !important; /* 28px/1024px */
  height: 4.67vh !important; /* 28px/600px */
}

.payment-name {
  font-size: 1.37vw; /* 14px/1024px */
  font-weight: 600;
  color: #111827;
  margin-bottom: 0.67vh; /* 4px/600px */
  text-align: center;
}

.payment-description {
  font-size: 1.17vw; /* 12px/1024px */
  color: #6b7280;
  text-align: center;
}

/* Total Amount Section */
.total-amount-section {
  background-color: #ffffff;
  border-top: 1px solid #e5e7eb;
  padding: 2.67vh 3.13vw; /* 16px 32px / 600px & 1024px */
  display: flex;
  justify-content: space-between;
  align-items: center;
  flex-shrink: 0;
}

.total-label {
  font-size: 1.37vw; /* 14px/1024px */
  font-weight: 600;
  color: #374151;
}

.total-price {
  display: flex;
  align-items: baseline;
  gap: 0.39vw; /* 4px/1024px */
}

.price-number {
  font-size: 2.73vw; /* 28px/1024px */
  font-weight: 700;
  color: #111827;
}

.price-unit {
  font-size: 1.56vw; /* 16px/1024px */
  font-weight: 500;
  color: #111827;
}

/* Footer Section */
.footer-section {
  background-color: #ffffff;
  border-top: 1px solid #f8fafc;
  display: flex;
  flex-direction: column;
  padding: 2.67vh 1.56vw; /* 16px / 600px & 1024px */
  position: relative;
  width: 100%;
  flex-shrink: 0;
}

.footer-container {
  display: flex;
  gap: 1.56vw; /* 16px/1024px */
  justify-content: center;
  width: 100%;
}

.footer-btn-back {
  all: unset;
  align-items: center;
  border: 1px solid #e2e8f0 !important;
  border-radius: 1.56vw !important; /* 16px/1024px */
  box-sizing: border-box;
  display: flex;
  gap: 0.78vw; /* 8px/1024px */
  justify-content: center;
  padding: 2.67vh 0px !important; /* 16px/600px */
  width: 47.75vw; /* 489px/1024px */
  cursor: pointer;
  background-color: white !important;
  text-transform: none !important;
  min-height: 10.67vh; /* 64px/600px */
}

.footer-btn-cancel {
  all: unset;
  align-items: center;
  background-color: #111827 !important;
  border-radius: 1.56vw !important; /* 16px/1024px */
  box-sizing: border-box;
  display: flex;
  gap: 0.78vw; /* 8px/1024px */
  justify-content: center;
  padding: 2.67vh 0px !important; /* 16px/600px */
  width: 47.56vw; /* 487px/1024px */
  cursor: pointer;
  text-transform: none !important;
  min-height: 10.67vh; /* 64px/600px */
}

.footer-icon {
  width: 2.34vw !important; /* 24px/1024px */
  height: 4vh !important; /* 24px/600px */
}

.footer-text {
  font-size: 2.34vw; /* 24px/1024px */
  font-weight: 700;
  line-height: 5.33vh; /* 32px/600px */
}

.footer-btn-back .footer-text {
  color: #0f172a;
}

.footer-btn-cancel .footer-text {
  color: #ffffff;
}
</style>
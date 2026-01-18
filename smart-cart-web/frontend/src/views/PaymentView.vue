<template>
  <div class="payment-page">
    <!-- Header Section -->
    <header class="header-section">
      <div class="header-container">
        <div class="store-name">SMART MART</div>
        <div class="header-actions">
          <button class="contrast-button">
            <img :src="iconContrast" alt="Contrast" class="action-icon" />
          </button>
          <div class="cart-info" @click="goToCart">
            <img :src="iconCart" alt="Cart" class="cart-icon-img" />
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
              <img :src="iconCoupon" alt="Coupon" class="title-icon" />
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
              <img :src="iconCreditCard" alt="Credit Card" class="payment-icon" />
            </div>
            <div class="payment-name">신용카드</div>
            <div class="payment-description">할부 및 일시불 결제</div>
          </div>

          <div class="payment-button" :class="{ active: paymentMethod === 'mobile' }" @click="paymentMethod = 'mobile'">
            <div class="payment-icon-wrapper">
              <img :src="iconMobile" alt="Mobile Pay" class="payment-icon" />
            </div>
            <div class="payment-name">모바일 페이</div>
            <div class="payment-description">카카오페이 / 네이버페이</div>
          </div>

          <div class="payment-button" :class="{ active: paymentMethod === 'point' }" @click="paymentMethod = 'point'">
            <div class="payment-icon-wrapper">
              <img :src="iconPoint" alt="Point" class="payment-icon" />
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
        <button class="footer-btn-back" @click="goBack">
          <div class="footer-icon-wrapper">
            <img :src="iconArrowBack" alt="Back" class="footer-icon" />
          </div>
          <div class="footer-text">이전으로 돌아가기</div>
        </button>

        <button class="footer-btn-cancel" @click="finishShopping">
          <img :src="iconFinish" alt="Finish" class="footer-icon" />
          <div class="footer-text">결제 및 쇼핑 종료</div>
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
/* Reset & Base */
* {
  box-sizing: border-box;
}

.payment-page {
  width: 1024px;
  height: 600px;
  display: flex;
  flex-direction: column;
  background: linear-gradient(0deg, #f9fafb 0%, #f9fafb 100%);
  font-family: 'Inter', sans-serif;
  overflow: hidden;
  margin: 0 auto;
  border: 1px solid #ddd;
}

/* Header */
.header-section {
  background-color: #ffffff;
  padding: 16px 32px;
  border-bottom: 1px solid #e5e7eb;
  flex-shrink: 0;
}

.header-container {
  display: flex;
  justify-content: space-between;
  align-items: center;
}

.store-name {
  font-size: 20px;
  font-weight: 700;
  color: #111827;
}

.header-actions {
  display: flex;
  align-items: center;
  gap: 20px;
}

.contrast-button {
  background-color: transparent;
  border: none;
  cursor: pointer;
  padding: 4px;
}

.action-icon {
  width: 24px;
  height: 24px;
  object-fit: contain;
}

.cart-info {
  display: flex;
  align-items: center;
  gap: 8px;
  cursor: pointer;
}

.cart-icon-img {
  width: 30px;
  height: 30px;
  object-fit: contain;
}

/* Main Section */
.main-section {
  flex: 1;
  padding: 24px 32px;
  overflow-y: auto;
}

.main-container {
  max-width: 960px;
  margin: 0 auto;
}

/* Coupon Section */
.coupon-section {
  background-color: #ffffff;
  padding: 24px;
  border-radius: 12px;
  margin-bottom: 24px;
  box-shadow: 0 1px 3px rgba(0, 0, 0, 0.1);
}

.section-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 20px;
  width: 100%;
}

.section-title {
  display: flex;
  align-items: center;
  gap: 8px;
}

.title-icon {
  width: 24px;
  height: 24px;
}

.title-text {
  font-size: 20px;
  font-weight: 700;
  color: #0f172a;
  line-height: 28px;
}

.section-description {
  font-size: 14px;
  font-weight: 300;
  color: #64748b;
  line-height: 20px;
  padding-left: 0;
}

.coupon-scroll-wrapper {
  max-height: 240px;
  overflow-y: auto;
  padding-right: 4px;
}

.coupon-grid {
  display: grid;
  grid-template-columns: repeat(2, 1fr);
  gap: 16px;
}

.coupon-item {
  display: flex;
  align-items: center;
  padding: 16px;
  border: 2px solid #e5e7eb;
  border-radius: 8px;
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
  margin-right: 12px;
  flex-shrink: 0;
}

.radio-circle {
  width: 20px;
  height: 20px;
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
  width: 8px;
  height: 8px;
  background-color: #ffffff;
  border-radius: 50%;
}

.coupon-content {
  flex: 1;
}

.coupon-name {
  font-size: 14px;
  font-weight: 600;
  color: #111827;
  margin-bottom: 4px;
}

.coupon-condition {
  font-size: 12px;
  color: #6b7280;
}

.coupon-discount {
  font-size: 16px;
  font-weight: 700;
  color: #dc2626;
  margin-left: 12px;
  flex-shrink: 0;
}

/* Payment Methods */
.payment-methods {
  display: grid;
  grid-template-columns: repeat(3, 1fr);
  gap: 16px;
}

.payment-button {
  display: flex;
  flex-direction: column;
  align-items: center;
  padding: 24px 16px;
  background-color: #ffffff;
  border: 2px solid #e5e7eb;
  border-radius: 12px;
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
  width: 80px;
  height: 80px;
  background-color: #f3f4f6;
  border-radius: 50%; /* Circle or very rounded */
  display: flex;
  align-items: center;
  justify-content: center;
  margin-bottom: 12px;
}

.payment-icon {
  width: 28px;
  height: 28px;
  object-fit: contain;
}

.payment-name {
  font-size: 14px;
  font-weight: 600;
  color: #111827;
  margin-bottom: 4px;
  text-align: center;
}

.payment-description {
  font-size: 12px;
  color: #6b7280;
  text-align: center;
}

/* Total Amount Section */
.total-amount-section {
  background-color: #ffffff;
  border-top: 1px solid #e5e7eb;
  padding: 16px 32px;
  display: flex;
  justify-content: space-between;
  align-items: center;
  flex-shrink: 0;
}

.total-label {
  font-size: 14px;
  font-weight: 600;
  color: #374151;
}

.total-price {
  display: flex;
  align-items: baseline;
  gap: 4px;
}

.price-number {
  font-size: 28px;
  font-weight: 700;
  color: #111827;
}

.price-unit {
  font-size: 16px;
  font-weight: 500;
  color: #111827;
}

/* Footer Section */
.footer-section {
  background-color: #ffffff;
  border-top: 1px solid #f8fafc;
  display: flex;
  flex-direction: column;
  padding: 16px;
  position: relative;
  width: 100%;
  flex-shrink: 0;
}

.footer-container {
  display: flex;
  gap: 16px;
  justify-content: center;
  width: 100%;
}

.footer-btn-back {
  all: unset;
  align-items: center;
  border: 1px solid #e2e8f0;
  border-radius: 16px;
  box-sizing: border-box;
  display: flex;
  gap: 8px;
  justify-content: center;
  padding: 16px 0px;
  width: 489px;
  cursor: pointer;
  background-color: white;
}

.footer-btn-cancel {
  all: unset;
  align-items: center;
  background-color: #111827;
  border-radius: 16px;
  box-sizing: border-box;
  display: flex;
  gap: 8px;
  justify-content: center;
  padding: 16.5px 0px 17.5px;
  width: 487px;
  cursor: pointer;
}

.footer-icon {
  width: 24px;
  height: 24px;
  object-fit: contain;
}

.footer-text {
  font-size: 24px;
  font-weight: 700;
  line-height: 32px;
}

.footer-btn-back .footer-text {
  color: #0f172a;
}

.footer-btn-cancel .footer-text {
  color: #ffffff;
}
</style>
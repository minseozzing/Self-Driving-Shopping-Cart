<template>
  <v-app>
    <div class="payment-page">
      <!-- Header Section -->
      <header class="header-section">
        <div class="header-container">
          <div class="store-name">카터가든</div>
          <div class="header-actions">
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
                <v-img :src="iconCoupon" alt="Coupon" class="title-icon coupon-icon"></v-img>
                <span class="title-text">사용 가능한 쿠폰</span>
              </div>
              <div class="section-description" v-if="userStore.userInfo?.user_id">
                쿠폰을 선택하여 할인을 적용하세요.
              </div>
            </div>

            <!-- 쿠폰 리스트 -->
            <div class="coupon-scroll-wrapper">
              <div v-if="coupons.length > 0" class="coupon-grid">
                <div
                  v-for="coupon in coupons"
                  :key="coupon.coupon_id"
                  class="coupon-item"
                  :class="{ selected: isSelected(coupon) }"
                  @click="selectCoupon(coupon)"
                >
                  <div class="coupon-radio">
                    <div class="radio-circle" :class="{ selected: isSelected(coupon) }"></div>
                  </div>
                  <div class="coupon-content">
                    <div class="coupon-name">{{ coupon.coupon_name }}</div>
                    <div class="coupon-condition">
                      만료일: {{ formatDate(coupon.expire_date) }}
                    </div>
                  </div>
                  <div class="coupon-discount">-{{ formatPrice(coupon.discount_amount) }}원</div>
                </div>
              </div>
              <div v-else class="no-coupon-message">
                사용 가능한 쿠폰이 없습니다.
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
        <div class="final-row">
          <div class="total-label">최종 결제 금액</div>
          <div class="total-price">
            <span class="original-price-strikethrough" v-if="cartStore.discountAmount > 0">
              {{ formatPrice(cartStore.totalProductPrice) }}원
            </span>
            <span class="price-number">{{ formatPrice(cartStore.finalPrice) }}</span>
            <span class="price-unit">원</span>
          </div>
        </div>
      </div>

      <!-- Footer Navigation -->
      <footer class="footer-section">
        <div class="footer-container">
          <v-btn class="footer-btn-back" variant="outlined" @click="goBack">
            <div class="footer-icon-wrapper">
              <v-img :src="iconArrowBack" alt="Back" class="footer-icon footer-icon-follow"></v-img>
            </div>
            <div class="footer-text">이전 화면</div>
          </v-btn>

          <v-btn class="footer-btn-cancel" @click="finishShopping">
            <v-img :src="iconFinish" alt="Finish" class="footer-icon footer-icon-list"></v-img>
            <div class="footer-text">결제 및 쇼핑 종료</div>
          </v-btn>
        </div>
      </footer>

      <!-- 결제 확인 다이얼로그 -->
      <v-dialog v-model="confirmDialog" max-width="500" persistent>
        <v-card class="pa-6 text-center mono-dialog" style="border-radius: 24px;">
          <v-card-title class="text-h5 font-weight-bold">결제 확인</v-card-title>
          <v-card-text class="text-body-1 py-4">
            <div class="mb-4">
              총 <span class="font-weight-bold mono-highlight">{{ formatPrice(cartStore.finalPrice) }}원</span>을<br>
              결제하시겠습니까?
            </div>
            <div class="tag-notice-box mono-tag-box">
              결제가 완료되면<br>
              <strong>장바구니가 초기화</strong>됩니다.
            </div>
          </v-card-text>
          <v-card-actions class="justify-center gap-4">
            <v-btn variant="text" color="grey-darken-1" @click="cancelPayment" class="px-6" style="font-size: 1.2rem;">취소</v-btn>
            <v-btn variant="flat" color="#166534" @click="processPayment" class="px-8 mono-confirm-btn" style="font-size: 1.2rem; height: 50px;">결제하기</v-btn>
          </v-card-actions>
        </v-card>
      </v-dialog>

    </div>
  </v-app>
</template>

<script setup>
import { ref, onMounted, computed } from 'vue';
import { useRouter } from 'vue-router';
import { useCartStore } from '@/store/cart';
import { useUserStore } from '@/store/user';
import { getUserCoupons } from '@/api/couponApi';
import SimplePaymentDialog from '@/components/common/SimplePaymentDialog.vue';

// Icon Imports
import iconCart from '@/assets/Cart.png';
import iconCoupon from '@/assets/coupon.png';
import iconCreditCard from '@/assets/credit_card_payment.png';
import iconMobile from '@/assets/mobile_payment.png';
import iconPoint from '@/assets/point_payment.png';
import iconArrowBack from '@/assets/arrow_back.png';
import iconFinish from '@/assets/finish.png';

const router = useRouter();
const cartStore = useCartStore();
const userStore = useUserStore();

// State
const paymentMethod = ref('card');
const coupons = ref([]);
const confirmDialog = ref(false); // 결제 확인 다이얼로그 상태

// Methods
const formatPrice = (price) => price.toLocaleString();

const formatDate = (dateStr) => {
  if (!dateStr) return '무제한';
  const date = new Date(dateStr);
  return date.toLocaleDateString();
};

const fetchCoupons = async () => {
  const userId = userStore.userInfo?.user_id;

  if (!userId) {
    coupons.value = [];
    return;
  }

  try {
    const data = await getUserCoupons(userId);
    // 사용하지 않은 쿠폰만 필터링
    coupons.value = (data.coupons || []).filter(c => !c.is_used);
  } catch (error) {
    console.error('Failed to fetch coupons:', error);
    coupons.value = [];
  }
};

const selectCoupon = (coupon) => {
  if (isSelected(coupon)) {
    // 이미 선택된 쿠폰을 다시 누르면 선택 해제
    cartStore.clearCoupon();
  } else {
    // 다른 쿠폰을 누르면 해당 쿠폰 적용 (중복 선택 불가, 자동 교체)
    cartStore.applyCoupon(coupon);
  }
};

const isSelected = (coupon) => {
  return cartStore.selectedCoupon && cartStore.selectedCoupon.coupon_id === coupon.coupon_id;
};

const goBack = () => {
  router.go(-1);
};

// 다이얼로그 오픈
const finishShopping = () => {
  confirmDialog.value = true;
};

// 결제 진행 및 장바구니 비우기
const processPayment = () => {
  // 1. 장바구니 비우기
  cartStore.clearCart();
  // 2. 다이얼로그 닫기
  confirmDialog.value = false;
  // 3. 완료 페이지로 이동
  router.push('/finish');
};

const cancelPayment = () => {
  confirmDialog.value = false;
};

const goToCart = () => {
  router.push('/cart');
};

onMounted(() => {
  fetchCoupons();
});
</script>

<style scoped>
/* Reset & Base */
* {
  box-sizing: border-box;
}

.payment-page {
  width: 100%;
  height: 100vh;
  display: flex;
  flex-direction: column;
  background: linear-gradient(0deg, #f9fafb 0%, #f9fafb 100%);
  font-family: var(--kiosk-font);
  overflow: hidden;
  margin: 0 auto;
  border: 1px solid #ddd;
}

/* Header */
.header-section {
  background-color: #ffffff;
  height: 10.67vh; /* CartView와 동일하게 맞춤 */
  padding: 0 1.56vw;
  display: flex;
  align-items: center;
  border-bottom: 1px solid #e5e7eb;
  flex-shrink: 0;
}

.header-container {
  display: flex;
  justify-content: space-between;
  align-items: center;
  width: 100%;
}

.store-name {
  font-family: 'Cafe24 Ssurround', 'Black Han Sans', var(--kiosk-font), sans-serif;
  font-size: 2.1vw;
  font-weight: 700;
  color: #166534;
  letter-spacing: -0.04em;
}

.header-actions {
  display: flex;
  align-items: center;
  gap: 1.95vw;
}

.cart-info {
  display: flex;
  align-items: center;
  gap: 0.78vw;
  cursor: pointer;
}

.cart-icon-img {
  width: 3.52vw !important;
  height: 7.33vh !important;
}

/* Main Section */
.main-section {
  flex: 1;
  padding: 2.0vh 1.56vw;
  overflow-y: auto;
}

/* Coupon Section */
.coupon-section {
  background-color: #ffffff;
  padding: 2.7vh 2.34vw; /* 2.9vh -> 2.7vh */
  border-radius: 1.17vw;
  margin-bottom: 2.2vh; /* 2.4vh -> 2.2vh */
  box-shadow: 0 1px 3px rgba(0, 0, 0, 0.1);
}

.section-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 2vh;
  width: 100%;
}

.section-title {
  display: flex;
  align-items: center;
  gap: 0.78vw;
  flex-shrink: 0;
}

.title-icon {
  width: 2.34vw !important;
  height: 3vh !important;
  flex-shrink: 0;
}

.title-text {
  font-size: 1.8vw;
  font-weight: 700;
  color: #14532d;
  line-height: 3.5vh;
  white-space: nowrap;
}

.section-description {
  font-size: 1.3vw;
  font-weight: 300;
  color: #64748b;
  line-height: 2.5vh;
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
  gap: 1.2vw; /* 1.4vw -> 1.2vw */
}

.coupon-item {
  display: flex;
  align-items: center;
  padding: 2.5vh 1.56vw;
  border: 2px solid #e5e7eb;
  border-radius: 0.78vw;
  cursor: pointer;
  transition: all 0.2s;
  background-color: #ffffff;
}

.coupon-item:hover {
  background-color: #f9fafb;
}

.coupon-item.selected {
  border-color: #166534;
  background-color: #ecfdf3;
}

.coupon-radio {
  margin-right: 1.17vw;
  flex-shrink: 0;
}

.radio-circle {
  width: 1.5vw;
  aspect-ratio: 1 / 1;
  border: 2px solid #d1d5db;
  border-radius: 50%;
  position: relative;
  transition: all 0.2s;
}

.radio-circle.selected {
  border-color: #166534;
  background-color: #166534;
}

.radio-circle.selected::after {
  content: '';
  position: absolute;
  top: 50%;
  left: 50%;
  transform: translate(-50%, -50%);
  width: 0.6vw;
  aspect-ratio: 1 / 1;
  background-color: #ffffff;
  border-radius: 50%;
}

.coupon-content {
  flex: 1;
}

.coupon-name {
  font-size: 1.37vw;
  font-weight: 600;
  color: #166534;
  margin-bottom: 0.67vh;
}

.coupon-condition {
  font-size: 1.17vw;
  color: #6b7280;
}

.coupon-discount {
  font-size: 1.56vw; /* 16px/1024px */
  font-weight: 700;
  color: #166534; /* 기본 검은색 */
  margin-left: 1.17vw; /* 12px/1024px */
  flex-shrink: 0;
}

.coupon-item.selected .coupon-discount {
  color: #166534;
}

.no-coupon-message {
  text-align: center;
  padding: 4vh;
  color: #6b7280;
  font-size: 1.5vw;
}

/* Payment Methods */
.payment-methods {
  display: grid;
  grid-template-columns: repeat(3, 1fr);
  gap: 1.2vw; /* 1.4vw -> 1.2vw */
}

.payment-button {
  display: flex;
  flex-direction: column;
  align-items: center;
  padding: 2.5vh 1.56vw; /* 1.5vh -> 2.5vh */
  background-color: #ffffff;
  border: 2px solid #e5e7eb;
  border-radius: 1.17vw;
  cursor: pointer;
  transition: all 0.2s;
}

.payment-button:hover {
  background-color: #f9fafb;
  border-color: #d1d5db;
}

.payment-button.active {
  border-color: #166534;
  background-color: #ecfdf3;
}


.payment-icon-wrapper {
  width: 7.5vw;
  aspect-ratio: 1 / 1;
  background-color: #f3f4f6;
  border-radius: 50%;
  display: flex;
  align-items: center;
  justify-content: center;
  margin-bottom: 1.2vh;
}

.payment-icon {
  width: 2.73vw !important;
  height: 4.67vh !important;
}

.payment-name {
  font-size: 1.6vw;
  font-weight: 600;
  color: #166534;
  margin-bottom: 0.4vh;
  text-align: center;
}

.payment-description {
  font-size: 1.17vw;
  color: #6b7280;
  text-align: center;
}

/* Total Amount Section */
.total-amount-section {
  background-color: #ffffff;
  border-top: 1px solid #e5e7eb;
  padding: 1.2vh 1.56vw;
  display: flex;
  align-items: center;
  justify-content: space-between;
  flex-shrink: 0;
}

.final-row {
  display: flex;
  justify-content: space-between;
  align-items: center;
  width: 100%;
}

.total-label {
  font-size: 1.37vw; /* 14px/1024px */
  font-weight: 600;
  color: #374151;
}

.total-price {
  display: flex;
  align-items: baseline;
  gap: 0.78vw; /* 8px/1024px */
}

.original-price-strikethrough {
  color: #9ca3af;
  font-size: 1.56vw;
  text-decoration: line-through;
  margin-right: 0.39vw;
}

.price-number {
  font-size: 2.73vw; /* 28px/1024px */
  font-weight: 700;
  color: #166534;
}

.price-unit {
  font-size: 1.56vw; /* 16px/1024px */
  font-weight: 500;
  color: #166534;
}

/* Footer Section */
.footer-section {
  background-color: #ffffff;
  border-top: 1px solid #166534;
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

.footer-btn-back {
  all: unset;
  align-items: center;
  border: 1px solid #166534 !important;
  border-radius: 16px !important;
  box-sizing: border-box;
  display: flex;
  gap: 0.78vw;
  justify-content: center;
  padding: 2.67vh 0px !important;
  min-height: 10.67vh;
  width: 47.75vw;
  cursor: pointer;
  background-color: white !important;
  text-transform: none !important;
  min-height: 10.67vh;
}

.footer-btn-cancel {
  all: unset;
  align-items: center;
  background-color: #166534 !important;
  border-radius: 16px !important;
  box-sizing: border-box;
  display: flex;
  gap: 0.78vw;
  justify-content: center;
  padding: 2.67vh 0px !important;
  min-height: 10.67vh;
  width: 47.56vw;
  cursor: pointer;
  text-transform: none !important;
  min-height: 10.67vh;
}

.footer-icon {
  display: block;
}

.footer-icon-follow {
  width: 2.34vw !important;
  height: 4vh !important;
}

.footer-icon-list {
  width: 2.34vw !important;
  height: 4vh !important;
  filter: brightness(0) invert(1);
}

.footer-text {
  font-size: 2.34vw;
  font-weight: 700;
  line-height: 5.33vh;
}

.footer-btn-back .footer-text {
  color: #14532d;
}

.footer-btn-cancel .footer-text {
  color: #ffffff;
}

/* Dialog Styles */
.mono-dialog {
  background-color: #ffffff !important;
  color: #166534 !important;
  border: 1px solid #e5e7eb;
  box-shadow: 0px 18px 40px -20px rgba(0, 0, 0, 0.35);
}

.mono-tag-box {
  background-color: #f5f5f5;
  border: 1px dashed #166534;
  color: #166534;
  padding: 16px;
  border-radius: 12px;
  line-height: 1.6;
}

.mono-highlight {
  color: #166534;
  font-size: 1.5rem;
}

.mono-confirm-btn {
  color: #ffffff !important;
  background-color: #166534 !important;
  border-radius: 12px !important;
}

.gap-4 {
  gap: 16px;
}
</style>

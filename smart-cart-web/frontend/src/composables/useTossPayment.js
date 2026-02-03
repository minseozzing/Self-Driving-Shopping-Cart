import { ref } from 'vue';
import { API_URL, TOSS_CLIENT_KEY } from '@/config';

export function useTossPayment() {
  const isLoading = ref(false);

  // 1. Toss SDK 로드 (내부 함수)
  const loadTossSdk = () => {
    return new Promise((resolve, reject) => {
      if (window.TossPayments) {
        resolve(window.TossPayments);
        return;
      }
      const script = document.createElement('script');
      script.src = 'https://js.tosspayments.com/v1/payment';
      script.onload = () => resolve(window.TossPayments);
      script.onerror = () => reject(new Error('Toss SDK 로드 실패'));
      document.head.appendChild(script);
    });
  };

  // 2. 결제 요청 함수
  const requestTossPayment = async ({ 
    paymentMethod, 
    mobilePayMethod, 
    amount, 
    orderName 
  }) => {
    isLoading.value = true;
    
    try {
      const tossPayments = await loadTossSdk();
      const toss = tossPayments(TOSS_CLIENT_KEY);
      
      const orderId = 'ORD-' + Date.now();
      
      // 결제 옵션 설정
      const options = {
        amount,
        orderId,
        orderName,
        successUrl: `${API_URL}/payment/toss/success`,
        failUrl: `${API_URL}/payment/toss/fail`,
      };

      let method = '카드'; // 기본값

      // 결제 수단별 로직 분기
      if (paymentMethod === 'mobile') {
        if (mobilePayMethod === 'kakao') {
          method = '카드'; 
          // 필요시 options.easyPay = '카카오페이' 등을 추가할 수 있음
        } else if (mobilePayMethod === 'toss') {
          method = '토스결제';
        }
      } 
      // 일반 신용카드인 경우 method는 '카드' 유지

      // Toss 결제창 호출
      await toss.requestPayment(method, options);
      
    } catch (error) {
      console.error('Toss Payment Error:', error);
      throw error; 
    } finally {
      isLoading.value = false;
    }
  };

  return {
    isLoading,
    requestTossPayment,
  };
}

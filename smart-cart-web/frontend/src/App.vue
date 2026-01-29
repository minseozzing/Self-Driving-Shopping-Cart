<script setup>
import { onMounted, watch } from 'vue';
import { useCartStore } from '@/store/cart';
import { useUserStore } from '@/store/user';
import { fetchLocationByCategory } from '@/api/locationApi';
import rosManager from '@/api/rosManager';

const cartStore = useCartStore();
const userStore = useUserStore();

onMounted(async () => {
  if (userStore.token) {
    await userStore.fetchUserInfo();
  }
  cartStore.loadAllProducts();

  // [추가] 앱 시작 시 카트보관함 위치를 로봇의 초기 위치로 설정
  try {
    const locations = await fetchLocationByCategory('카트보관함');
    if (Array.isArray(locations) && locations.length > 0) {
      const storage = locations[0];
      // ROS 연결 대기 후 전송 (약간의 딜레이 필요할 수 있음)
      setTimeout(() => {
        rosManager.sendInitialPose(storage.pos_x, storage.pos_y);
      }, 1000); 
    }
  } catch (error) {
    console.warn('초기 위치 설정 실패:', error);
  }

  const socket = new WebSocket('ws://localhost:8765');

  socket.onmessage = (event) => {
    const productId = event.data.trim();
    if (productId) {
      console.log('RFID scan received:', productId);
      cartStore.handleRfidScan(productId);
    }
  };
});

watch(() => userStore.token, (nextToken, prevToken) => {
  if (nextToken !== prevToken) {
    cartStore.clearCart();
  }
});
</script>

<template>
  <div class="app-container">
    <router-view />
  </div>
</template>

<style>
html,
body {
  margin: 0;
  padding: 0;
  width: 100%;
  height: 100%;
  overflow: hidden;
}

#app {
  width: 100%;
  height: 100%;
  overflow: hidden;
  font-family: Avenir, Helvetica, Arial, sans-serif;
  -webkit-font-smoothing: antialiased;
  -moz-osx-font-smoothing: grayscale;
  color: #2c3e50;
}

.app-container {
  width: 100%;
  height: 100%;
  overflow: hidden;
}
</style>

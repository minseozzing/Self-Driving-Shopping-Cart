<script setup>
import { onMounted, watch } from 'vue';
import { useCartStore } from '@/store/cart';
import { useUserStore } from '@/store/user';

const cartStore = useCartStore();
const userStore = useUserStore();

onMounted(async () => {
  if (userStore.token) {
    await userStore.fetchUserInfo();
  }
  cartStore.loadAllProducts();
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

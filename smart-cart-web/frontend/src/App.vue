<script setup>
import { onMounted } from 'vue';
import { useCartStore } from '@/store/cart';

const cartStore = useCartStore();

onMounted(() => {
  cartStore.loadAllProducts();
  const socket = new WebSocket('ws://localhost:8765');

  socket.onmessage = (event) => {
    const productId = event.data.trim();
    if (productId) {
      // EC2 통신 없이 Store 내부의 로컬 리스트에서 검색 및 추가
      cartStore.addProductByLocalId(productId);
    }
  };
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

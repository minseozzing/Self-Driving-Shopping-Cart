<template>
  <div class="app-container">
    <TheNavbar />
    <router-view />
  </div>
</template>

<script setup>
import TheNavbar from '@/components/common/TheNavbar.vue'
</script>

<style>
#app {
  font-family: Avenir, Helvetica, Arial, sans-serif;
  -webkit-font-smoothing: antialiased;
  -moz-osx-font-smoothing: grayscale;
  color: #2c3e50;
}
</style>

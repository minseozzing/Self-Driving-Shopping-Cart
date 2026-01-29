<template>
  <main class="thanks-page">
    <div class="thanks-card">
      <div class="icon-section">
        <v-icon size="12vh" color="#111">mdi-check-circle-outline</v-icon>
      </div>
      <h1 class="thanks-title">이용해주셔서 감사합니다</h1>
      <p class="thanks-desc">카트가 안전하게 반납 장소로 이동합니다.</p>
    </div>
  </main>
</template>

<script setup>
import { onMounted } from 'vue'
import { playSound } from '@/utils/audio'

onMounted(() => {
  playSound('audio/finish.wav')
})
</script>

<style scoped>
.thanks-page {
  width: 100vw;
  height: 100vh;
  display: flex;
  align-items: center;
  justify-content: center;
  /* 7인치 화면에서 눈이 편안한 밝은 회색 배경 */
  background: #f5f5f5; 
  font-family: var(--kiosk-font);
  color: #14532d;
  text-align: center;
  overflow: hidden;
}

.thanks-card {
  width: 70vw;
  padding: 8vh 5vw;
  border-radius: 32px;
  background: #ffffff;
  /* 부드러운 그림자로 입체감 부여 */
  box-shadow: 0 20px 50px rgba(0, 0, 0, 0.08); 
  display: flex;
  flex-direction: column;
  align-items: center;
  gap: 3vh;
}

.icon-section {
  margin-bottom: 1vh;
}

.thanks-title {
  margin: 0;
  /* 600px 높이에서 가독성이 가장 좋은 크기 */
  font-size: 7vh; 
  font-weight: 800;
  line-height: 1.2;
}

.thanks-desc {
  margin: 0;
  font-size: 3.5vh;
  font-weight: 500;
  color: #666666;
}

/* 등장 애니메이션 (선택 사항) */
.thanks-card {
  animation: popIn 0.5s ease-out;
}

@keyframes popIn {
  from { opacity: 0; transform: scale(0.9); }
  to { opacity: 1; transform: scale(1); }
}
</style>

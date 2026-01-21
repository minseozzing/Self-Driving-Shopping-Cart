<template>
  <main class="finish-page">
    <header v-if="!showParkingKeyboard" class="hero">
      <h1>쇼핑 종료</h1>
      <p>카트를 어떻게 보낼까요?</p>
    </header>

    <section :class="['choice-grid', { 'minimized': showParking }]">
      <button class="choice-card return" type="button" @click="goThanks">
        <v-icon size="6vh">mdi-tray-arrow-down</v-icon>
        <span class="choice-title">즉시 반납</span>
      </button>

      <button
        class="choice-card park"
        type="button"
        @click="showParking = true"
        :class="{ 'selected': showParking }"
      >
        <v-icon size="6vh">mdi-car-select</v-icon>
        <span class="choice-title">주차장 이동</span>
      </button>
    </section>

    <section v-if="showParking" :class="['parking-area', { 'keyboard-on': showParkingKeyboard }]">
      <div class="input-container">
        <input
          ref="parkingInput"
          v-model="parkingSpot"
          type="text"
          placeholder="주차 위치(예: B2-14)"
          @focus="showParkingKeyboard = true"
        />
        <button class="go-btn" @click="goGuide">이동 시작</button>
      </div>
    </section>

    <virtual-keyboard
      :isActive="showParkingKeyboard"
      @input="handleParkingKeyboardInput"
      @done="showParkingKeyboard = false"
      @close="showParkingKeyboard = false"
    />
  </main>
</template>

<script setup>
import { ref } from 'vue'
import { useRouter } from 'vue-router'
import VirtualKeyboard from '@/components/common/VirtualKeyboard.vue'

const router = useRouter()
const showParking = ref(false)
const parkingSpot = ref('')
const showParkingKeyboard = ref(false)

const handleParkingKeyboardInput = (key) => {
  if (key === 'Backspace') {
    parkingSpot.value = parkingSpot.value.slice(0, -1)
  } else if (key === 'Enter') {
    showParkingKeyboard.value = false
  } else {
    parkingSpot.value += key
  }
}

const goThanks = () => router.push('/thanks')
const goGuide = () => {
  if (!parkingSpot.value.trim()) return
  router.push({
    path: '/guide',
    query: { from: 'finish', parking: parkingSpot.value.trim() }
  })
}
</script>

<style scoped>
.finish-page {
  width: 100vw;
  height: 100vh;
  padding: 3vh 5vw;
  display: flex;
  flex-direction: column;
  align-items: center;
  background: #f5f5f5;
  font-family: "Jua", sans-serif;
  overflow: hidden;
}

.hero {
  text-align: center;
  margin-bottom: 3vh;
}
.hero h1 { font-size: 5vh; margin: 0; }
.hero p { font-size: 2.5vh; color: #666; }

/* 선택 카드 그리드 */
.choice-grid {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 2vw;
  width: 100%;
  flex: 0 0 45vh; /* 기본 높이 */
  transition: all 0.3s ease;
}

/* 주차 입력 시 카드 높이를 대폭 줄여 빈 공간 방지 */
.choice-grid.minimized {
  flex: 0 0 20vh;
}

.choice-card {
  background: #fff;
  border-radius: 16px;
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  gap: 1.5vh;
  border: 1px solid #ddd;
  box-shadow: 0 4px 12px rgba(0,0,0,0.05);
  cursor: pointer;
}

.choice-card.selected {
  border: 3px solid #333; /* 주황색 대신 무채색 강조 */
  background: #f9f9f9;
}

.choice-title { font-size: 3.5vh; font-weight: 700; }

/* 주차 입력 영역 */
.parking-area {
  width: 100%;
  margin-top: 3vh;
  transition: transform 0.3s ease;
}

/* ⭐ 키보드 올라올 때 이동 수치를 현실적으로 조정 (-28vh -> -15vh) */
.parking-area.keyboard-on {
  transform: translateY(-15vh);
}

.input-container {
  display: flex;
  gap: 1vw;
  background: #fff;
  padding: 1.5vh;
  border-radius: 12px;
  border: 1px solid #ccc;
  width: 80vw;
  margin: 0 auto;
}

.input-container input {
  flex: 1;
  border: none;
  outline: none;
  font-size: 3vh;
  padding: 0 1vw;
}

.go-btn {
  background: #111;
  color: #fff;
  padding: 0 4vw;
  height: 7vh;
  border-radius: 8px;
  font-size: 2.5vh;
  font-weight: 700;
  border: none;
}
</style>
<template>
  <main class="finish-page">
    <header class="hero">
      <h1>쇼핑이 끝났습니다.</h1>
      <p>어떻게 도와드릴까요?</p>
    </header>

    <section class="choice-grid">
      <button class="choice-card return" type="button" @click="goThanks">
        <span class="icon-circle" aria-hidden="true">
          <img :src="returnIcon" alt="return icon" class="icon-image" />
        </span>
        <span class="choice-title">여기서 바로 반납</span>
        <span class="choice-desc">카트 반납함으로 자율주행</span>
      </button>

      <button
        class="choice-card park"
        type="button"
        @click="showParking = true"
      >
        <span class="icon-circle" aria-hidden="true">
          <img :src="parkingIcon" alt="parking icon" class="icon-image" />
        </span>
        <span class="choice-title">주차장까지 이동</span>
        <span class="choice-desc">차량까지 자율주행 서비스</span>
      </button>
    </section>

    <section v-if="showParking" class="parking-panel">
      <h2>주차 위치 입력</h2>
      <div class="input-row">
        <label class="field">
          <input
            ref="parkingInput"
            v-model="parkingSpot"
            type="text"
            placeholder="예: B2-14"
            :class="{ 'input-error': errorParking }"
            @focus="showParkingKeyboard = true"
          />
          <p v-if="errorParking" class="error-message">주차 위치를 입력해주세요.</p>
        </label>
        <button class="primary-btn" type="button" @click="goGuide">
          이동 시작
        </button>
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
import returnIcon from '@/assets/return.png'
import parkingIcon from '@/assets/parking.png'

const router = useRouter()
const showParking = ref(false)
const parkingSpot = ref('')
const errorParking = ref(false)
const showParkingKeyboard = ref(false)
const parkingInput = ref(null)

const goThanks = () => {
  router.push('/thanks')
}

const handleParkingKeyboardInput = (key) => {
  if (key === 'Backspace') {
    parkingSpot.value = parkingSpot.value.slice(0, -1)
  } else {
    parkingSpot.value += key
  }
}

const goGuide = () => {
  errorParking.value = !parkingSpot.value.trim()
  if (errorParking.value) return
  router.push({
    path: '/guide',
    query: { from: 'finish', parking: parkingSpot.value.trim() }
  })
}
</script>

<style scoped>
/* 브라우저 기본 여백 리셋 및 박스 크기 고정 */
:global(body), :global(html) {
  margin: 0;
  padding: 0;
  overflow: hidden;
  width: 100%;
  height: 100%;
}

.finish-page {
  --ink: #101010;
  /* 화면에 꽉 채우기 */
  width: 100vw;
  height: 100vh;
  padding: 30px; 
  box-sizing: border-box; /* 패딩이 크기에 영향을 주지 않도록 설정 */
  
  display: flex;
  flex-direction: column;
  align-items: center;
  gap: 20px;
  background: #ffffff;
  font-family: "Jua", sans-serif;
  color: var(--ink);
}

.hero {
  text-align: center;
  flex-shrink: 0; /* 헤더 크기 유지 */
}

.hero h1 {
  margin: 0;
  font-size: 40px;
}

.hero p {
  margin: 10px 0 0;
  font-size: 24px;
  font-weight: 600;
  color: #666;
}

/* 카드 영역이 남은 화면 높이를 모두 차지하게 함 */
.choice-grid {
  flex: 1; 
  width: 100%;
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 20px;
  min-height: 0; /* Flex 자식의 넘침 방지 */
}

.choice-card {
  height: 100%; /* 그리드 칸을 꽉 채움 */
  border-radius: 32px;
  padding: 20px;
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  gap: 15px;
  border: none;
  cursor: pointer;
  transition: all 0.2s ease;
  box-shadow: 0 15px 35px rgba(0, 0, 0, 0.1);
}

.choice-card.return { background: #a9a9a9; color: #ffffff; }
.choice-card.park { background: #0a0a0a; color: #ffffff; }

.icon-circle {
  width: 80px;
  height: 80px;
  border-radius: 50%;
  background: rgba(255, 255, 255, 0.2);
  display: grid;
  place-items: center;
}

.icon-image {
  width: 40px;
  height: 40px;
}

.choice-title {
  font-size: 28px;
  font-weight: 700;
}

.choice-desc {
  font-size: 18px;
  opacity: 0.9;
}

/* 주차 입력창 패널 */
.parking-panel {
  width: 100%;
  max-width: 800px; /* 너무 퍼지지 않게 조절 */
  background: #f8f8f8;
  border-radius: 24px;
  padding: 25px;
  box-shadow: 0 10px 25px rgba(0, 0, 0, 0.05);
  flex-shrink: 0; /* 입력창 높이 고정 */
}

.input-row {
  display: flex;
  gap: 15px;
  align-items: flex-start;
}

.field input {
  width: 100%;
  height: 60px;
  border-radius: 15px;
  border: 2px solid #ddd;
  padding: 0 20px;
  font-size: 22px;
  box-sizing: border-box;
}

.input-error { border-color: #ff4d4d; }


/* 수정된 에러 메시지 스타일 */
.field {
  flex: 1;
  display: flex; /* 내부 요소를 수직으로 정렬하기 위해 추가 */
  flex-direction: column; 
  /* position: relative; 는 이제 필요 없으므로 삭제해도 무방합니다 */
}

.error-message {
  color: #ff4d4d;
  font-size: 16px; /* 가독성을 위해 살짝 키움 */
  font-weight: 600;
  margin-top: 8px; /* 입력창과의 간격 확보 */
  margin-bottom: 0;
  text-align: left;
  /* position: absolute; 를 삭제하여 겹침 방지 */
}

/* 주차 입력창 패널 하단 여백 최적화 */
.parking-panel {
  width: 100%;
  max-width: 800px;
  background: #f8f8f8;
  border-radius: 24px;
  padding: 25px 25px 35px 25px; /* 에러 메시지 공간을 위해 하단 패딩 살짝 추가 */
  box-shadow: 0 10px 25px rgba(0, 0, 0, 0.05);
  flex-shrink: 0;
}

.primary-btn {
  height: 60px;
  padding: 0 40px;
  border-radius: 15px;
  border: none;
  background: #000000;
  color: #ffffff;
  font-size: 22px;
  font-weight: 700;
  cursor: pointer;
  white-space: nowrap;
}
</style>
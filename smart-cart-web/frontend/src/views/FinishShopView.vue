<template>
  <main class="finish-page">
    <header class="hero">
      <h1>쇼핑이 끝났습니다!</h1>
      <p>카트를 어떻게 도와드릴까요?</p>
    </header>

    <section class="choice-grid">
      <button class="choice-card return" type="button" @click="goThanks">
        <div class="icon-circle">
          <v-icon size="10vh" color="white">mdi-tray-arrow-down</v-icon>
        </div>
        <span class="choice-title">여기서 바로 반납</span>
        <span class="choice-desc">카트 반납함으로 자율주행합니다.</span>
      </button>

      <button class="choice-card park" type="button" @click="openParkingModal">
        <div class="icon-circle">
          <v-icon size="10vh" color="white">mdi-car-select</v-icon>
        </div>
        <span class="choice-title">주차장까지 이동</span>
        <span class="choice-desc">차량 앞까지 카트가 따라옵니다.</span>
      </button>
    </section>

    <div v-if="showParkingModal" class="modal-overlay" @click.self="closeParkingModal">
      <div :class="['parking-modal', { 'keyboard-up': showParkingKeyboard }]">
        <div class="modal-header">
          <h2>주차 위치 입력</h2>
          <v-btn icon="mdi-close" variant="text" @click="closeParkingModal"></v-btn>
        </div>
        
        <div class="modal-body">
          <div class="field">
            <input
              ref="parkingInput"
              v-model="parkingSpot"
              type="text"
              placeholder="예: B2-14"
              @focus="showParkingKeyboard = true"
            />
          </div>
          <button class="primary-btn" type="button" @click="goGuide">
            이동 시작
          </button>
        </div>
      </div>
    </div>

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
import { getLocationByCode, getLocationsByCategory } from '@/api/productApi'

const router = useRouter()
const showParkingModal = ref(false)
const parkingSpot = ref('')
const showParkingKeyboard = ref(false)

const openParkingModal = () => {
  showParkingModal.value = true
}

const closeParkingModal = () => {
  showParkingModal.value = false
  showParkingKeyboard.value = false
}

const handleParkingKeyboardInput = (key) => {
  if (key === 'Backspace') {
    parkingSpot.value = parkingSpot.value.slice(0, -1)
  } else if (key === 'Enter') {
    showParkingKeyboard.value = false
  } else {
    parkingSpot.value += key
  }
}

const goThanks = async () => {
  try {
    // 카트보관함 위치 정보 조회 (기본적으로 첫 번째 보관함으로 이동한다고 가정)
    const locations = await getLocationsByCategory('카트보관함');
    const target = locations.length > 0 ? locations[0] : null;
    
    if (target) {
      router.push({
        path: '/guide',
        query: { 
          from: 'finish', 
          name: '카트 반납함',
          code: target.location_code,
          x: target.pos_x,
          y: target.pos_y
        }
      });
    } else {
      router.push('/thanks');
    }
  } catch (error) {
    console.error(error);
    router.push('/thanks');
  }
}

const goGuide = async () => {
  if (!parkingSpot.value.trim()) return
  
  try {
    const location = await getLocationByCode(parkingSpot.value.trim());
    
    // 주차장 카테고리인지 확인 (DB에 저장된 카테고리명이 '주차장'이라고 가정)
    if (location && location.category === '주차장') {
      router.push({
        path: '/guide',
        query: { 
          from: 'finish', 
          name: '내 주차 위치',
          code: location.location_code,
          x: location.pos_x,
          y: location.pos_y
        }
      });
    } else {
      alert('유효한 주차 위치가 아닙니다.');
    }
  } catch (error) {
    console.error(error);
    alert('위치 정보를 불러오는 데 실패했습니다.');
  }
}
</script>

<style scoped>
.finish-page {
  width: 100vw;
  height: 100vh;
  padding: 4vh 5vw;
  display: flex;
  flex-direction: column;
  align-items: center;
  background: #f5f5f5;
  font-family: "Jua", sans-serif;
  overflow: hidden;
}

/* 헤더 폰트 확대 */
.hero { text-align: center; margin-bottom: 4vh; }
.hero h1 { font-size: 6vh; margin: 0; color: #111; }
.hero p { font-size: 3vh; color: #666; margin-top: 1vh; }

/* 선택 카드 레이아웃 */
.choice-grid {
  flex: 1;
  width: 100%;
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 3vw;
}

.choice-card {
  background: #fff;
  border-radius: 24px;
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  gap: 2vh;
  border: none;
  box-shadow: 0 10px 30px rgba(0,0,0,0.1);
  transition: transform 0.2s;
}

/* 1. 여기서 바로 반납 (기존 스타일 유지) */
.choice-card.return .icon-circle { background: #666; }
.choice-card.return .choice-title { color: #111; }
.choice-card.return .choice-desc { color: #888; }

/* 2. ⭐ 주차장까지 이동 (검은 배경 & 흰 글씨 적용) */
.choice-card.park {
  background: #111; /* 검은색 배경 */
  color: #fff;      /* 흰색 글씨 */
}

.choice-card.park .icon-circle {
  background: rgba(255, 255, 255, 0.1); /* 아이콘 배경은 투명도 있는 흰색으로 대비 */
}

.choice-card.park .choice-title {
  color: #fff;      /* 제목 흰색 */
  font-size: 4vh;
  font-weight: 700;
}

.choice-card.park .choice-desc {
  color: rgba(255, 255, 255, 0.7); /* 설명은 살짝 흐린 흰색으로 가독성 확보 */
  font-size: 2vh;
}


.icon-circle {
  width: 15vh;
  height: 15vh;
  border-radius: 50%;
  display: grid;
  place-items: center;
}

.choice-title { font-size: 4vh; font-weight: 700; color: #111; }
.choice-desc { font-size: 2vh; color: #888; }

/* ⭐ 중앙 모달 스타일 */
.modal-overlay {
  position: fixed;
  top: 0; left: 0; right: 0; bottom: 0;
  background: rgba(0, 0, 0, 0.5);
  display: flex;
  align-items: center;
  justify-content: center;
  z-index: 1000;
}

.parking-modal {
  width: 60vw;
  background: #fff;
  border-radius: 24px;
  padding: 4vh;
  box-shadow: 0 20px 50px rgba(0,0,0,0.3);
  transition: transform 0.3s ease;
}

/* 키보드가 켜지면 모달을 위로 밀어올림 */
.parking-modal.keyboard-up {
  transform: translateY(-15vh);
}

.modal-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 3vh;
}

.modal-header h2 { font-size: 3.5vh; margin: 0; }

.modal-body {
  display: flex;
  flex-direction: column;
  gap: 2vh;
}

.field input {
  width: 100%;
  height: 9vh;
  border-radius: 12px;
  border: 2px solid #ddd;
  padding: 0 2vw;
  font-size: 4vh;
  text-align: center;
}

.primary-btn {
  height: 9vh;
  background: #111;
  color: #fff;
  border-radius: 12px;
  font-size: 3.5vh;
  font-weight: 700;
  border: none;
}
</style>
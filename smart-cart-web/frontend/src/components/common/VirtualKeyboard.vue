<template>
  <div v-if="isActive" class="virtual-keyboard-overlay" @click="closeKeyboard">
    <div class="virtual-keyboard" @click.stop>
      <div class="keyboard-row" v-for="(row, rowIndex) in currentLayout" :key="rowIndex">
        <button 
          v-if="rowIndex === 2" 
          @mousedown.prevent="toggleShift" 
          class="key-btn special shift" 
          :class="{ active: isShift }"
        >
          {{ isShift ? '⬆' : '⇧' }}
        </button>

        <button 
          v-for="key in row" 
          :key="key" 
          @mousedown.prevent="inputKey(key)" 
          class="key-btn"
        >
          {{ isShift && !isKorean ? key.toUpperCase() : key }}
        </button>

        <button 
          v-if="rowIndex === 2" 
          @mousedown.prevent="backspace" 
          class="key-btn special backspace"
        >
          ⌫
        </button>
      </div>

      <div class="keyboard-row control-row">
        <button @mousedown.prevent="toggleLayout" class="key-btn special mode-change">
          {{ isNumberMode ? 'ABC' : '123' }}
        </button>
        <button @mousedown.prevent="changeLanguage" class="key-btn special lang-change">
          🌐
        </button>
        <button @mousedown.prevent="inputKey(' ')" class="key-btn space">
          스페이스
        </button>
        <button @mousedown.prevent="done" class="key-btn special done-btn">
          ↵
        </button>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, computed, defineProps, defineEmits } from 'vue';
import * as Hangul from 'hangul-js'; // npm install hangul-js 필요

const props = defineProps({
  isActive: Boolean,
});

const emit = defineEmits(['input', 'done', 'close']);

const isKorean = ref(true); // 기본 한글 모드
const isShift = ref(false);
const isNumberMode = ref(false);

// 레이아웃 정의
const layouts = {
  kor: [
    ['ㅂ', 'ㅈ', 'ㄷ', 'ㄱ', 'ㅅ', 'ㅛ', 'ㅕ', 'ㅑ', 'ㅐ', 'ㅔ'],
    ['ㅁ', 'ㄴ', 'ㅇ', 'ㄹ', 'ㅎ', 'ㅗ', 'ㅓ', 'ㅏ', 'ㅣ'],
    ['ㅋ', 'ㅌ', 'ㅊ', 'ㅍ', 'ㅠ', 'ㅜ', 'ㅡ']
  ],
  eng: [
    ['q', 'w', 'e', 'r', 't', 'y', 'u', 'i', 'o', 'p'],
    ['a', 's', 'd', 'f', 'g', 'h', 'j', 'k', 'l'],
    ['z', 'x', 'c', 'v', 'b', 'n', 'm']
  ],
  num: [
    ['1', '2', '3', '4', '5', '6', '7', '8', '9', '0'],
    ['-', '/', ':', ';', '(', ')', '$', '&', '@', '"'],
    ['.', ',', '?', '!', "'"]
  ]
};

const currentLayout = computed(() => {
  if (isNumberMode.value) return layouts.num;
  return isKorean.value ? layouts.kor : layouts.eng;
});

const inputKey = (key) => {
  let finalKey = key;
  if (!isKorean.value && isShift.value) {
    finalKey = key.toUpperCase();
  }
  emit('input', finalKey);
  if (isShift.value) isShift.value = false;
};

const backspace = () => emit('input', 'Backspace');
const toggleShift = () => (isShift.value = !isShift.value);
const toggleLayout = () => (isNumberMode.value = !isNumberMode.value);
const changeLanguage = () => {
  isKorean.value = !isKorean.value;
  isNumberMode.value = false;
};
const done = () => emit('done');
const closeKeyboard = () => emit('close');
</script>

<style scoped>
.virtual-keyboard-overlay {
  position: fixed;
  bottom: 0; left: 0; right: 0; top: 0;
  /* 상단 회색 가림막 제거 (완전 투명) */
  background: transparent; 
  display: flex;
  align-items: flex-end;
  justify-content: center;
  z-index: 9999;
  /* 오버레이가 입력창 클릭을 방해하지 않도록 함 */
  pointer-events: none; 
}

.virtual-keyboard {
  background: #d1d4d9;
  /* 가로 너비 확장 (96vw) */
  width: 60vw; 
  padding: 12px;
  display: flex;
  flex-direction: column;
  gap: 1.2vh;
  border-radius: 15px 15px 0 0;
  box-shadow: 0 -5px 20px rgba(0,0,0,0.2);
  /* 키보드 본체는 다시 클릭 가능하게 설정 */
  pointer-events: auto; 
}

.keyboard-row {
  display: flex;
  gap: 8px;
  justify-content: center;
}

.key-btn {
  flex: 1;
  /* 세로 높이 최적화 */
  height: 8vh; 
  background: #ffffff;
  border: none;
  border-radius: 8px;
  font-size: 3.2vh;
  font-weight: 600;
  color: #000;
  display: flex;
  align-items: center;
  justify-content: center;
  box-shadow: 0 2px 0 rgba(0,0,0,0.2);
}

.key-btn.special {
  background: #adb4bd;
  flex: 1.4;
  font-size: 2.5vh;
}

.key-btn.space {
  flex: 5;
}

.key-btn.done-btn {
  background: #4a90e2;
  color: white;
}
</style>
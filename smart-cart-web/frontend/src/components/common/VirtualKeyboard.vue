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
          {{ getDisplayKey(key) }}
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
          {{ isNumberMode ? '한/영' : '123' }}
        </button>
        <button @mousedown.prevent="changeLanguage" class="key-btn special lang-change">
          🌐
        </button>
        <button @mousedown.prevent="inputKey(' ')" class="key-btn space">
          Space
        </button>
        <button @mousedown.prevent="done" class="key-btn special done-btn">
          완료
        </button>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, computed, defineProps, defineEmits } from 'vue';
import * as Hangul from 'hangul-js';

const props = defineProps({
  isActive: Boolean,
});

const emit = defineEmits(['input', 'done', 'close']);

const isKorean = ref(true);
const isShift = ref(false);
const isNumberMode = ref(false);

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

// 한글 쌍자음/복합모음 매핑
const shiftMap = {
  'ㅂ': 'ㅃ', 'ㅈ': 'ㅉ', 'ㄷ': 'ㄸ', 'ㄱ': 'ㄲ', 'ㅅ': 'ㅆ',
  'ㅐ': 'ㅒ', 'ㅔ': 'ㅖ'
};

const currentLayout = computed(() => {
  if (isNumberMode.value) return layouts.num;
  return isKorean.value ? layouts.kor : layouts.eng;
});

const getDisplayKey = (key) => {
  if (isNumberMode.value) return key;
  if (isShift.value) {
    if (isKorean.value) {
      return shiftMap[key] || key;
    } else {
      return key.toUpperCase();
    }
  }
  return key;
};

const inputKey = (key) => {
  let finalKey = key;
  if (isShift.value) {
    if (isKorean.value) {
      finalKey = shiftMap[key] || key;
    } else if (!isKorean.value) {
      finalKey = key.toUpperCase();
    }
  }
  
  emit('input', finalKey);
  
  // Shift는 한 번 입력 후 해제 (일반적인 모바일 키보드 동작)
  if (isShift.value) isShift.value = false;
};

const backspace = () => emit('input', 'Backspace');
const toggleShift = () => (isShift.value = !isShift.value);
const toggleLayout = () => {
    isNumberMode.value = !isNumberMode.value;
    // 숫자 모드로 갈 때 한글 모드 상태는 유지하되, 숫자패드에서 돌아올 때를 위해 로직 조정 가능
};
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
  background: transparent; /* 배경 투명하게 변경 */
  display: flex;
  align-items: flex-end;
  justify-content: center;
  z-index: 9999;
  pointer-events: auto; /* 여백 터치 시 닫힘 기능 유지 */
}

.virtual-keyboard {
  background: #ECEFF1; /* 밝은 회색 톤 */
  width: 100%; /* 전체 너비 사용 (모바일 친화적) */
  max-width: 800px; /* 너무 늘어지지 않게 제한 */
  padding: 16px 12px 30px 12px; /* 하단 패딩 넉넉하게 */
  display: flex;
  flex-direction: column;
  gap: 10px;
  border-radius: 20px 20px 0 0;
  box-shadow: 0 -4px 24px rgba(0,0,0,0.15);
  pointer-events: auto;
  animation: slideUp 0.3s ease-out;
}

@keyframes slideUp {
  from { transform: translateY(100%); opacity: 0; }
  to { transform: translateY(0); opacity: 1; }
}

.keyboard-row {
  display: flex;
  gap: 6px;
  justify-content: center;
  width: 100%;
}

.key-btn {
  flex: 1;
  height: 56px;
  background: #FFFFFF;
  border: none;
  border-radius: 8px; /* 둥근 모서리 */
  font-size: 20px;
  font-weight: 500;
  color: #37474F;
  display: flex;
  align-items: center;
  justify-content: center;
  box-shadow: 0 1px 3px rgba(0,0,0,0.12);
  transition: all 0.1s active;
  cursor: pointer;
  user-select: none;
}

.key-btn:active {
  background: #F5F5F5;
  transform: translateY(1px);
  box-shadow: none;
}

.key-btn.special {
  background: #CFD8DC;
  flex: 1.5;
  font-size: 16px;
  font-weight: 600;
}

.key-btn.space {
  flex: 4;
}

.key-btn.done-btn {
  background: #2196F3;
  color: white;
  font-weight: bold;
}

.key-btn.done-btn:active {
  background: #1976D2;
}

.key-btn.shift.active {
  background: #ffffff;
  color: #2196F3;
  border: 2px solid #2196F3;
}
</style>
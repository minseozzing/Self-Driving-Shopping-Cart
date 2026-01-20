<template>
  <main class="login-page">
    <header class="hero">
      <p class="tagline">회원 로그인</p>
    </header>

    <section class="login-card" aria-label="회원 로그인">
      <label class="field">
        <span class="field-label">아이디</span>
        <input 
          ref="usernameInput"
          type="text" 
          placeholder="아이디를 입력하세요" 
          v-model="username" 
          :class="{ 'input-error': errorUsername }" 
          @focus="focusedInput = 'username'; showKeyboard = true"
        />
        <p v-if="errorUsername" class="error-message">아이디를 입력해주세요.</p>
      </label>
      <label class="field">
        <span class="field-label">비밀번호</span>
        <input 
          ref="passwordInput"
          type="password" 
          placeholder="비밀번호를 입력하세요" 
          v-model="password" 
          :class="{ 'input-error': errorPassword, 'password-input': true }" 
          @focus="focusedInput = 'password'; showKeyboard = true"
        />
        <p v-if="errorPassword" class="error-message">비밀번호를 입력해주세요.</p>
      </label>
      <button class="primary-btn" type="button" @click="handleLogin">로그인</button>
      <button class="secondary-btn" type="button" @click="goToProducts">비회원으로 계속하기</button>
    </section>

    <virtual-keyboard
      :isActive="showKeyboard"
      @input="handleKeyboardInput"
      @done="showKeyboard = false"
      @close="showKeyboard = false"
    />
  </main>
</template>

<script setup>
import { ref } from 'vue'
import { useRouter } from 'vue-router'
import { useUserStore } from '@/store/user'
import VirtualKeyboard from '@/components/common/VirtualKeyboard.vue'

const router = useRouter()
const userStore = useUserStore()
const username = ref('')
const password = ref('')
const errorUsername = ref(false)
const errorPassword = ref(false)
const showKeyboard = ref(false)
const focusedInput = ref('')
const usernameInput = ref(null)
const passwordInput = ref(null)

const handleKeyboardInput = (key) => {
  if (key === 'Backspace') {
    if (focusedInput.value === 'username') {
      username.value = username.value.slice(0, -1)
    } else if (focusedInput.value === 'password') {
      password.value = password.value.slice(0, -1)
    }
  } else {
    if (focusedInput.value === 'username') {
      username.value += key
    } else if (focusedInput.value === 'password') {
      password.value += key
    }
  }
}

const goToProducts = () => {
  router.push('/products')
}

const handleLogin = async() => {
  errorUsername.value = !username.value.trim()
  errorPassword.value = !password.value.trim()
  if (errorUsername.value || errorPassword.value) {
    return
  }
  // 실제 로그인 로직을 여기에 추가 (예: API 호출)
  try {
    // 스토어의 login 액션 호출
    await userStore.login(username.value, password.value)
    
    // 3. 로그인 성공 시 처리
    // (선택사항) 상세 정보를 확실히 가져오고 싶으면 여기서 호출
    // await userStore.fetchUserInfo() 
    
    alert(`${userStore.getUserName}님 환영합니다!`)
    router.push('/products')
    
  } catch (error) {
    // 4. 실패 시 처리 (백엔드 에러 메시지 띄우기)
    alert('아이디 또는 비밀번호를 확인해주세요.')
    // console.log(error.response.data.message) // 백엔드 메시지 확인용
  }
}
</script>

<style scoped>
.login-page {
  --brand-orange: #f5a100;
  --ink: #101010;
  min-height: 100dvh;
  padding: 72px 24px 80px;
  display: flex;
  flex-direction: column;
  align-items: center;
  gap: 40px;
  background: white; /* Changed from radial-gradient to solid white */
  font-family: "Jua", "NanumSquare", "Noto Sans KR", "Apple SD Gothic Neo",
    sans-serif;
  color: var(--ink);
}

.hero {
  text-align: center;
  animation: rise-in 700ms ease-out;
}
.tagline {
  margin-top: 14px;
  font-size: clamp(24px, 3vw, 32px); /* Increased size */
  font-weight: 800; /* Made bolder */
}

.login-card {
  width: min(480px, 100%);
  background: #ffffff;
  border-radius: 28px;
  padding: 36px 32px;
  display: flex;
  flex-direction: column;
  gap: 18px;
  box-shadow: 0 18px 40px rgba(0, 0, 0, 0.12);
  border: 2px solid #2a2a2a;
  animation: rise-in 800ms ease-out;
}

.field {
  display: flex;
  flex-direction: column;
  gap: 8px;
  font-size: 16px;
}

.field-label {
  font-weight: 600;
}

.field input {
  height: 46px;
  border-radius: 14px;
  border: 1px solid #2a2a2a;
  padding: 0 14px;
  font-size: 18px;
  font-weight: 500;
  font-family: inherit;
  /* 일반 입력창은 자간을 넓게 유지해도 좋습니다 */
  letter-spacing: 0.05em; 
}

.password-input {
  /* 비밀번호 점(●)의 자간이 너무 넓으면 안 보일 수 있으므로 적절히 조절 */
  letter-spacing: 0.3em; 
  /* 일부 폰트에서 점이 작게 나오는 문제를 방지하기 위해 시스템 폰트 우선 적용 */
  font-family: 'caption', sans-serif !important;
}

/* 비밀번호 입력 시 점의 크기를 키우고 싶을 때 */
.password-input::placeholder {
  letter-spacing: normal; /* placeholder는 자간 정상으로 */
}

.input-error {
  border-color: red;
}

.error-message {
  color: red;
  font-size: 12px;
  margin: 0;
}

.primary-btn,
.secondary-btn {
  height: 52px;
  border-radius: 16px;
  font-size: 18px;
  font-weight: 600;
  border: none;
  cursor: pointer;
  transition: transform 180ms ease, box-shadow 180ms ease;
}

.primary-btn {
  background: #060606;
  color: #ffffff;
  box-shadow: 0 12px 26px rgba(0, 0, 0, 0.2);
}

.secondary-btn {
  background: #ffffff;
  border: 2px solid #2a2a2a;
  color: var(--ink);
}

.primary-btn:hover,
.secondary-btn:hover {
  transform: translateY(-3px);
}

@keyframes rise-in {
  from {
    opacity: 0;
    transform: translateY(18px);
  }
  to {
    opacity: 1;
    transform: translateY(0);
  }
}

@media (max-width: 768px) {
  .login-page {
    padding-top: 56px;
  }
}
</style>

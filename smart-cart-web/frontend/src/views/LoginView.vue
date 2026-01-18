<template>
  <main class="login-page">
    <header class="hero">
      <p class="tagline">회원 로그인</p>
    </header>

    <section class="login-card" aria-label="회원 로그인">
      <label class="field">
        <span class="field-label">아이디</span>
        <input type="text" placeholder="아이디를 입력하세요" v-model="username" :class="{ 'input-error': errorUsername }" @input="errorUsername = false" />
        <p v-if="errorUsername" class="error-message">아이디를 입력해주세요.</p>
      </label>
      <label class="field">
        <span class="field-label">비밀번호</span>
        <input type="password" placeholder="비밀번호를 입력하세요" v-model="password" :class="{ 'input-error': errorPassword }" @input="errorPassword = false" />
        <p v-if="errorPassword" class="error-message">비밀번호를 입력해주세요.</p>
      </label>
      <button class="primary-btn" type="button" @click="handleLogin">로그인</button>
      <button class="secondary-btn" type="button" @click="goToProducts">비회원으로 계속하기</button>
    </section>
  </main>
</template>

<script setup>
import { ref } from 'vue'
import { useRouter } from 'vue-router'

const router = useRouter()
const username = ref('')
const password = ref('')
const errorUsername = ref(false)
const errorPassword = ref(false)

const goToProducts = () => {
  router.push('/products')
}

const handleLogin = () => {
  errorUsername.value = !username.value.trim()
  errorPassword.value = !password.value.trim()
  if (errorUsername.value || errorPassword.value) {
    return
  }
  // 실제 로그인 로직을 여기에 추가 (예: API 호출)
  // 임시로 /products로 이동
  router.push('/products')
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
  font-size: 16px;
  font-family: inherit;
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

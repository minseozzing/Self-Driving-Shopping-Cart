<template>
  <main class="home-page">
    <header class="hero">
      <div class="logo-line">
        <span class="logo-mini">구미 </span>
        <span class="logo-main">E</span>
        <span class="logo-mini">반 </span>
        <span class="logo-main">마트</span>
      </div>
      <p class="tagline">쇼핑을 시작해보세요!</p>
    </header>

    <section class="choice-grid">
      <RouterLink class="choice-card member" to="/login">
        <span class="icon-circle" aria-hidden="true">
          <svg viewBox="0 0 24 24" focusable="false">
            <circle cx="12" cy="8" r="3.4" />
            <path d="M5.5 19.5c1.6-3.2 4.3-4.8 6.5-4.8s4.9 1.6 6.5 4.8" />
          </svg>
        </span>
        <span class="choice-label">회원</span>
      </RouterLink>

      <RouterLink class="choice-card guest" to="/products">
        <span class="icon-circle" aria-hidden="true">
          <svg viewBox="0 0 24 24" focusable="false">
            <circle cx="8" cy="9" r="2.6" />
            <circle cx="16" cy="9" r="2.6" />
            <path d="M3.5 19c1.2-2.6 3.4-4 5.5-4s4.3 1.4 5.5 4" />
            <path d="M10.5 19c1.2-2.6 3.4-4 5.5-4s4.3 1.4 5.5 4" />
          </svg>
        </span>
        <span class="choice-label">비회원</span>
      </RouterLink>
    </section>
  </main>
</template>

<style scoped>
.home-page {
  --brand-orange: #f5a100;
  --ink: #101010;
  position: relative;
  height: 100vh; /* 고정 높이 */
  padding: 8vh 4vw; /* 72px 24px 대신 % 단위 사용 */
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center; /* 중앙 정렬 */
  gap: 6vh; /* 요소 간 간격 확대 */
  background: white;
  font-family: "Jua", sans-serif;
  color: var(--ink);
  overflow: hidden;
}

.hero {
  text-align: center;
  z-index: 1;
}

.logo-line {
  display: flex;
  align-items: baseline;
  justify-content: center;
  gap: 1.5vw;
}

.logo-mini {
  font-size: 2.5vw; /* 약 25px */
  letter-spacing: 0.5vw;
  font-weight: 600;
}

.logo-main {
  font-size: 10vw; /* 7인치에서 시원하게 보이도록 확대 */
  font-weight: 700;
  color: var(--brand-orange);
}

.tagline {
  margin-top: 2vh;
  font-size: 3vw; /* 약 30px */
}

.choice-grid {
  width: 90vw;
  display: grid;
  grid-template-columns: repeat(2, 1fr);
  gap: 4vw;
  z-index: 1;
}

.choice-card {
  height: 45vh; /* 화면 높이의 절반 가량 차지 */
  border-radius: 32px;
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  gap: 3vh;
  text-decoration: none;
  box-shadow: 0 18px 40px rgba(0, 0, 0, 0.12);
  border: 3px solid transparent;
}

.choice-card.member {
  background: #ffffff;
  color: var(--ink);
  border-color: #2a2a2a;
}

.choice-card.guest {
  background: #060606;
  color: #ffffff;
}

.icon-circle {
  width: 8vw;
  height: 8vw;
  background: rgba(0, 0, 0, 0.08);
  border-radius: 50%;
  display: grid;
  place-items: center;
}

.choice-card.guest .icon-circle {
  background: rgba(255, 255, 255, 0.12);
}

.icon-circle svg {
  width: 4vw;
  height: 4vw;
  stroke: currentColor;
}

.choice-label {
  font-size: 4.5vw; /* 터치 버튼 글자 확대 */
  font-weight: 600;
}
</style>
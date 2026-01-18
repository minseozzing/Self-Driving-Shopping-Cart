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
  --surface: #ffffff;
  --shadow-soft: 0 18px 40px rgba(0, 0, 0, 0.12);
  position: relative;
  min-height: 100dvh;
  padding: 72px 24px 80px;
  display: flex;
  flex-direction: column;
  align-items: center;
  gap: 44px;
  background: white; /* Changed from radial-gradient to solid white */
  font-family: "Jua", "NanumSquare", "Noto Sans KR", "Apple SD Gothic Neo",
    sans-serif;
  color: var(--ink);
  overflow: hidden;
}

.home-page::before,
.home-page::after {
  content: "";
  position: absolute;
  width: 420px;
  height: 420px;
  border-radius: 50%;
  z-index: 0;
  filter: blur(2px);
  opacity: 0.15;
}

.home-page::before {
  top: -140px;
  right: -140px;
  background: radial-gradient(circle, #f5a100 0%, transparent 70%);
}

.home-page::after {
  bottom: -200px;
  left: -140px;
  background: radial-gradient(circle, #111111 0%, transparent 70%);
}

.hero {
  text-align: center;
  z-index: 1;
  animation: rise-in 700ms ease-out;
}

.logo-line {
  display: flex;
  align-items: flex-end;
  justify-content: center;
  gap: 10px;
}

.logo-mini {
  font-size: 22px;
  letter-spacing: 6px;
  font-weight: 600;
}

.logo-main {
  font-size: clamp(56px, 9vw, 110px);
  font-weight: 700;
  color: var(--brand-orange);
  letter-spacing: 4px;
}

.tagline {
  margin-top: 14px;
  font-size: clamp(18px, 2.5vw, 26px);
}

.choice-grid {
  width: min(960px, 100%);
  display: grid;
  grid-template-columns: repeat(2, minmax(0, 1fr));
  gap: 28px;
  z-index: 1;
}

.choice-card {
  min-height: 240px;
  border-radius: 32px;
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  gap: 18px;
  text-decoration: none;
  transition: transform 220ms ease, box-shadow 220ms ease;
  box-shadow: var(--shadow-soft);
  border: 2px solid transparent;
  animation: rise-in 800ms ease-out;
}

.choice-card:nth-child(2) {
  animation-delay: 120ms;
}

.choice-card.member {
  background: var(--surface);
  color: var(--ink);
  border-color: #2a2a2a;
}

.choice-card.guest {
  background: #060606;
  color: #ffffff;
}

.choice-card:hover,
.choice-card:focus-visible {
  transform: translateY(-6px);
  box-shadow: 0 24px 45px rgba(0, 0, 0, 0.18);
}

.icon-circle {
  width: 66px;
  height: 66px;
  border-radius: 50%;
  display: grid;
  place-items: center;
  background: rgba(0, 0, 0, 0.08);
}

.choice-card.guest .icon-circle {
  background: rgba(255, 255, 255, 0.12);
}

.icon-circle svg {
  width: 32px;
  height: 32px;
  fill: none;
  stroke-width: 2;
  stroke: currentColor;
}

.choice-label {
  font-size: 26px;
  font-weight: 600;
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
  .home-page {
    padding-top: 56px;
  }

  .choice-grid {
    grid-template-columns: 1fr;
  }
}
</style>
<template>
  <main class="thanks-page">
    <div class="card">
      <h1>이용해주셔서 감사합니다</h1>
      <p>안전하게 반납 장소로 이동합니다.</p>
    </div>
  </main>
</template>

<style scoped>
.thanks-page {
  min-height: 100dvh;
  display: grid;
  place-items: center;
  background: #ffffff;
  font-family: "Jua", "NanumSquare", "Noto Sans KR", "Apple SD Gothic Neo",
    sans-serif;
  color: #101010;
  text-align: center;
}

.card {
  padding: 36px 48px;
  border-radius: 28px;
  background: #f6f6f6;
  box-shadow: 0 18px 40px rgba(0, 0, 0, 0.1);
}

.card h1 {
  margin: 0 0 10px;
  font-size: clamp(26px, 4vw, 40px);
}

.card p {
  margin: 0;
  font-size: 18px;
  color: #5a5a5a;
}
</style>

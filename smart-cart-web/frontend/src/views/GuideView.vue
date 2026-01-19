<template>
  <main class="guide-page">
    <section class="panel info-panel">
      <div class="status">
        <p class="status-line">{{ statusText }}</p>
      </div>
      <div class="icon-wrap" aria-hidden="true">
        <img :src="iconSrc" alt="icon" class="icon-image" />
      </div>
      <div class="destination">
        <p class="dest-title">유기농 야채 코너</p>
        <p class="dest-code">A3</p>
      </div>
    </section>

    <section class="panel map-panel" aria-label="지도">
      <div class="map-body">
        <div class="map-placeholder">지도 영역</div>
      </div>
    </section>

    <div class="actions">
      <button class="action-btn ghost" type="button" @click="goBack">
        <span class="btn-icon" aria-hidden="true">
          <img :src="locationIcon" alt="location icon" class="btn-icon-image" />
        </span>
        목적지 변경 (Change)
      </button>

      <button
        class="action-btn primary"
        type="button"
        @click="togglePause"
      >
        <span class="btn-icon" aria-hidden="true">
          <img :src="btnIconSrc" alt="pause/play icon" class="btn-icon-image" />
        </span>
        {{ pauseLabel }}
      </button>
    </div>
  </main>
</template>

<script setup>
import { computed, ref } from 'vue'
import { useRoute, useRouter } from 'vue-router'
import moveIcon from '@/assets/move.png'
import pauseIcon from '@/assets/pause.png'
import playIcon from '@/assets/play.png'
import locationIcon from '@/assets/location.png'

const route = useRoute()
const router = useRouter()
const isPaused = ref(false)

const source = computed(() => {
  const querySource = String(route.query.from || '')
  if (querySource === 'finish' || querySource === 'products') {
    return querySource
  }

  const historyBack = router.options.history.state.back || ''
  if (historyBack.includes('/finish')) {
    return 'finish'
  }
  if (historyBack.includes('/products')) {
    return 'products'
  }

  return 'products'
})

const statusText = computed(() =>
  source.value === 'finish' ? '주차 위치로 이동 중' : '물건 탐색 중'
)
const pauseLabel = computed(() =>
  isPaused.value ? '주행 시작 (Start)' : '일시 정지 (Stop)'
)

const iconSrc = computed(() => moveIcon) // Assuming move.png for exploration

const btnIconSrc = computed(() =>
  isPaused.value ? playIcon : pauseIcon
)

const goBack = () => {
  router.push(source.value === 'finish' ? '/finish' : '/products')
}

const togglePause = () => {
  isPaused.value = !isPaused.value
}
</script>

<style scoped>
/* 1. 키오스크 전체 화면에서 스크롤과 여백을 완전히 제거 */
:global(body), :global(html) {
  margin: 0;
  padding: 0;
  overflow: hidden; /* 스크롤 방지 */
  width: 100%;
  height: 100%;
}

.guide-page {
  --brand-orange: #f5a100;
  --ink: #101010;
  
  /* 2. 고정 픽셀 대신 뷰포트(화면 전체) 단위 사용 */
  width: 100vw; 
  height: 100vh;
  
  display: grid;
  /* 상단 패널 영역(1fr)과 하단 버튼 영역(고정 높이) 분리 */
  grid-template-columns: 1fr 1fr;
  grid-template-rows: 1fr 120px; /* 하단 버튼 높이를 적절히 조절 */
  
  background: #f7f7f7;
  font-family: "Jua", "NanumSquare", "Noto Sans KR", sans-serif;
  color: var(--ink);
  box-sizing: border-box;
}

.panel {
  background: #ffffff;
  /* 여백을 %나 화면 비율에 맞게 조정하여 꽉 차게 만듦 */
  margin: 10px; 
  border-radius: 20px;
  box-shadow: 0 10px 25px rgba(0, 0, 0, 0.08);
  border: 1px solid #ececec;
  display: flex;
  flex-direction: column;
  justify-content: center;
  align-items: center; /* 내용 중앙 정렬 */
}

.info-panel {
  gap: 20px;
}

/* 지도 영역이 패널 안에서 꽉 차도록 설정 */
.map-panel {
  padding: 20px;
}

.map-body {
  width: 100%;
  height: 100%;
  display: grid;
  place-items: center;
  background: #f9fafc;
  border-radius: 15px;
  border: 1px solid #eef0f3;
}

.status {
  font-size: 32px;
  font-weight: 600;
}

.icon-wrap {
  width: 140px;
  height: 140px;
  border-radius: 50%;
  background: #0b0b0b;
  display: grid;
  place-items: center;
}

.icon-image {
  width: 80px;
  height: 80px;
}

.destination {
  color: #2b6df6;
  text-align: center;
}

.dest-title {
  font-size: 24px;
  margin: 0;
}

.dest-code {
  font-size: 30px;
  margin: 10px 0 0;
}

/* 3. 하단 버튼 영역을 바닥에 딱 붙이고 꽉 채우기 */
.actions {
  grid-column: 1 / -1; /* 가로 전체 차지 */
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 0;
  height: 100%; /* grid-template-rows에서 설정한 120px을 다 씀 */
}

.action-btn {
  height: 100%; /* 부모 높이 꽉 채우기 */
  border: none;
  font-size: 24px;
  font-weight: 600;
  cursor: pointer;
  display: inline-flex;
  align-items: center;
  justify-content: center;
  gap: 15px;
}

/* 왼쪽 버튼 (하얀색) */
.action-btn.ghost {
  background: #ffffff;
  border-top: 1px solid #d6d8dc;
  color: var(--ink);
}

/* 오른쪽 버튼 (검정색) */
.action-btn.primary {
  background: #0a0a0a;
  color: #ffffff;
}

.btn-icon {
  display: flex;
  align-items: center;
  justify-content: center;
}

.btn-icon-image {
  width: 30px;
  height: 30px;
  display: block;
}
</style>

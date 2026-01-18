<template>
<<<<<<< HEAD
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

.btn-icon-image {
  width: 30px;
  height: 30px;
}
</style>
=======
  <v-app class="kiosk-app">
    <div class="d-flex flex-column fill-height bg-grey-lighten-5">
      
      <div class="d-flex flex-grow-1 align-center justify-center pa-6 overflow-hidden">
        
        <v-card 
          class="camera-frame rounded-xl elevation-3 d-flex align-center justify-center bg-black overflow-hidden"
          style="width: 100%; height: 100%; max-height: 80vh;"
        >
          <img 
            :src="videoUrl" 
            alt="Robot Camera Feed"
            style="width: 100%; height: 100%; object-fit: contain;"
          />

          <div v-if="!isConnected" class="position-absolute text-white text-center">
            <v-icon size="64" class="mb-2">mdi-camera-off</v-icon>
            <div class="text-h5">카메라 연결 중...</div>
          </div>
        </v-card>
      </div>

      <footer class="bg-white px-6 py-4 border-t d-flex gap-4 z-index-10" style="height: 15vh; flex-shrink: 0;">
        
        <v-btn
          variant="outlined"
          color="grey-darken-4"
          class="flex-grow-1 rounded-xl font-weight-bold border-opacity-50 bg-white"
          style="height: 100%; font-size: 3vh; border: 2px solid #E5E7EB;"
          @click="goToProductList"
        >
          <v-icon start style="font-size: 4vh;" class="mr-2">mdi-magnify</v-icon>
          상품 검색
        </v-btn>

        <v-btn
          color="#111827"
          class="flex-grow-1 rounded-xl text-white font-weight-bold"
          style="height: 100%; font-size: 3vh;"
          elevation="0"
          @click="stopFollowing"
        >
          <v-icon start style="font-size: 4vh;" class="mr-2">mdi-exit-to-app</v-icon>
          따라가기 종료
        </v-btn>

      </footer>
    </div>
  </v-app>
</template>

<script setup>
import { ref, onMounted, onUnmounted } from 'vue';
import { useRouter } from 'vue-router';
// npm install socket.io-client 필요
import { io } from "socket.io-client"; 

const router = useRouter();

// =====================
// 1. 상태 데이터
// =====================
const isConnected = ref(true); // 연결 상태 확인용
const socket = ref(null);

// [방법 A] MJPEG 스트리밍 주소 (Jetson의 IP:Port)
// 실제 Jetson IP로 변경 필요. 예: http://192.168.0.X:5000/video_feed
const videoUrl = ref('http://localhost:5000/video_feed'); 

// [방법 B] 소켓 이미지 데이터 (Base64)
const socketImageSrc = ref('');


// =====================
// 2. 소켓 연결 및 로직
// =====================
onMounted(() => {
  // 1. 소켓 서버 연결 (Flask/Node 서버 주소)
  socket.value = io('http://localhost:5000'); 

  socket.value.on('connect', () => {
    console.log('Socket connected');
    isConnected.value = true;
    
    // 로봇에게 "따라가기 모드 시작" 명령 전송
    socket.value.emit('command', { type: 'start_follow' });
  });

  socket.value.on('disconnect', () => {
    console.log('Socket disconnected');
    isConnected.value = false;
  });

  // [방법 B 사용 시] 서버에서 'video_frame' 이벤트로 이미지를 줄 때
  socket.value.on('video_frame', (data) => {
    // data는 base64 문자열 (예: "data:image/jpeg;base64,/9j/4AAQ...")
    socketImageSrc.value = data; 
  });
});

onUnmounted(() => {
  if (socket.value) {
    // 페이지를 나갈 때 소켓 연결 종료
    socket.value.disconnect();
  }
});


// =====================
// 3. 버튼 동작 함수
// =====================

// 상품 검색 (목록 화면으로 이동)
const goToProductList = () => {
  console.log("상품 검색 화면으로 이동");
  router.push({ name: 'products' }); // ProductListView의 라우터 이름
};

// 따라가기 종료 (로봇 정지 명령 후 목록 화면 이동)
const stopFollowing = () => {
  console.log("따라가기 종료");
  
  // 로봇에게 정지 명령 전송
  if (socket.value) {
    socket.value.emit('command', { type: 'stop_follow' });
  }

  alert("안내를 종료하고 복귀합니다.");
  router.push({ name: 'products' });
};

</script>

<style scoped>
.kiosk-app {
  font-family: 'Pretendard', -apple-system, BlinkMacSystemFont, system-ui, Roboto, sans-serif;
  user-select: none;
}

/* 비디오 프레임 스타일 */
.camera-frame {
  border: 4px solid #374151; /* 진한 회색 테두리 (모니터 느낌) */
  box-shadow: 0 10px 15px -3px rgba(0, 0, 0, 0.1), 0 4px 6px -2px rgba(0, 0, 0, 0.05);
}
</style>
>>>>>>> b2b6190b5e92154ff974d241faf8dd28e3b3b470

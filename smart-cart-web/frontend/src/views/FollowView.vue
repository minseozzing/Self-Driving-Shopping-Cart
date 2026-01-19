<template>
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

      <footer class="footer-section">
        <div class="footer-container">
          <v-btn class="footer-btn-follow" variant="outlined" @click="goToProductList">
            <div class="footer-btn-content">
              <div class="footer-icon-wrapper">
                <v-img :src="iconToList" alt="Search" class="footer-icon-follow"></v-img>
              </div>
              <div class="footer-text-follow">상품 검색</div>
            </div>
          </v-btn>

          <v-btn class="footer-btn-list" @click="stopFollowing">
            <div class="footer-btn-content">
              <v-img :src="iconFinish" alt="Stop" class="footer-icon-list"></v-img>
              <div class="footer-text-list">따라가기 종료</div>
            </div>
          </v-btn>
        </div>
      </footer>
    </div>
  </v-app>
</template>

<script setup>
import { ref, onMounted, onUnmounted } from 'vue';
import { useRouter } from 'vue-router';
// npm install socket.io-client 필요
import { io } from "socket.io-client"; 

// Icon Imports
import iconToList from '@/assets/ToList.png';
import iconFinish from '@/assets/finish.png';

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

/* Footer Navigation */
.footer-section {
  align-items: flex-start;
  background-color: #ffffff;
  border-top: 1px solid #f8fafc;
  display: flex;
  flex-direction: column;
  padding: 2.67vh 1.56vw;
  position: relative;
  width: 100%;
  flex-shrink: 0;
}

.footer-container {
  align-items: flex-start;
  align-self: stretch;
  display: flex;
  flex: 0 0 auto;
  gap: 1.56vw;
  justify-content: center;
  position: relative;
  width: 100%;
}

.footer-btn-follow {
  all: unset;
  align-items: center;
  border: 1px solid #e2e8f0 !important;
  border-radius: 16px !important;
  box-sizing: border-box;
  display: flex;
  justify-content: center;
  padding: 2.67vh 0px !important;
  min-height: 10.67vh;
  position: relative;
  width: 47.75vw;
  cursor: pointer;
  text-transform: none !important;
}

.footer-btn-content {
  display: flex;
  align-items: center;
  gap: 0.78vw;
}

.footer-icon-wrapper {
  align-items: flex-start;
  display: inline-flex;
  flex: 0 0 auto;
  flex-direction: column;
  position: relative;
}

.footer-icon-follow {
  height: 4vh !important;
  width: 2.34vw !important;
}

.footer-text-follow {
  color: #0f172a;
  font-size: 2.34vw;
  font-weight: 700;
  line-height: 5.33vh;
}

.footer-btn-list {
  all: unset;
  align-items: center;
  background-color: #111827 !important;
  border-radius: 16px !important;
  box-sizing: border-box;
  display: flex;
  justify-content: center;
  padding: 2.67vh 0px !important;
  min-height: 10.67vh;
  position: relative;
  width: 47.56vw;
  cursor: pointer;
  text-transform: none !important;
}

.footer-icon-list {
  height: 3.75vh !important;
  width: 2.2vw !important;
}

.footer-text-list {
  color: #ffffff;
  font-size: 2.34vw;
  font-weight: 700;
  line-height: 5.33vh;
}
</style>

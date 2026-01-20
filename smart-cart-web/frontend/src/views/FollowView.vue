<template>
  <v-app class="kiosk-app">
    <div class="d-flex flex-column fill-height bg-grey-lighten-5">
      
      <div class="d-flex flex-grow-1 align-center justify-center pa-6 overflow-hidden">
        
        <v-card 
          class="camera-frame rounded-xl elevation-3 d-flex align-center justify-center bg-black overflow-hidden"
          style="width: 100%; height: 100%; max-height: 80vh;"
        >
          <img 
            v-if="isConnected"
            :src="videoUrl" 
            alt="Robot Camera Feed"
            style="width: 100%; height: 100%; object-fit: contain;"
          />

          <div v-if="!isConnected" class="position-absolute text-white text-center">
            <v-icon size="64" class="mb-2">mdi-wifi-off</v-icon>
            <div class="text-h5">로봇 연결 중...</div>
            <div class="text-subtitle-1 mt-2">{{ jetsonIp }}</div>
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
import { ref, onMounted, onUnmounted, computed } from 'vue';
import { useRouter } from 'vue-router';
// [핵심 변경] socket.io 제거 -> roslib import 방식 변경
import * as ROSLIB from 'roslib'; 

// Icon Imports
import iconToList from '@/assets/ToList.png';
import iconFinish from '@/assets/finish.png';

const router = useRouter();

// ==========================================
// 1. 설정 (여기를 실제 Jetson IP로 변경하세요!)
// ==========================================
const jetsonIp = '192.168.0.100'; // <--- [중요] 실제 IP 입력 필요
const isConnected = ref(false);
const ros = ref(null);
const modeTopic = ref(null);

// [영상 주소] web_video_server 스트리밍 URL (Jetson 8080포트)
const videoUrl = computed(() => {
  // topic 파라미터는 Jetson 코드에서 송출하는 이미지 토픽명이어야 함 (예: /camera/processed)
  return `http://${jetsonIp}:8080/stream?topic=/camera/processed&type=mjpeg&quality=50`;
});

// =====================
// 2. ROS 연결 및 로직
// =====================
onMounted(() => {
  // ROSBridge 연결 (Jetson 9090포트)
  ros.value = new ROSLIB.Ros({
    url: `ws://${jetsonIp}:9090`
  });

  ros.value.on('connection', () => {
    console.log('Connected to websocket server.');
    isConnected.value = true;
    
    // 토픽 설정 및 명령 전송
    initTopics();
    
    // 연결되자마자 'FOLLOW' 모드 시작 명령 전송
    // (약간의 딜레이를 주어 안정적으로 전송)
    setTimeout(() => {
      sendCommand('FOLLOW');
    }, 500);
  });

  ros.value.on('error', (error) => {
    console.log('Error connecting to websocket server: ', error);
    isConnected.value = false;
  });

  ros.value.on('close', () => {
    console.log('Connection to websocket server closed.');
    isConnected.value = false;
  });
});

const initTopics = () => {
  // Jetson이 구독하고 있는 모드 변경 토픽 (/robot/mode)
  modeTopic.value = new ROSLIB.Topic({
    ros: ros.value,
    name: '/robot/mode', 
    messageType: 'std_msgs/String'
  });
};

const sendCommand = (modeStr) => {
  if (!modeTopic.value) return;
  
  const msg = new ROSLIB.Message({
    data: modeStr
  });
  modeTopic.value.publish(msg);
  console.log(`Command sent: ${modeStr}`);
};

onUnmounted(() => {
  if (ros.value) {
    // 페이지 나갈 때 연결 종료
    ros.value.close();
  }
});

// =====================
// 3. 버튼 동작 함수
// =====================

// 상품 검색 (목록 화면으로 이동)
const goToProductList = () => {
  console.log("상품 검색 화면으로 이동");
  // 이동 전 정지 명령 전송
  sendCommand('STOP');
  router.push({ name: 'products' }); 
};

// 따라가기 종료 (로봇 정지 명령 후 목록 화면 이동)
const stopFollowing = () => {
  console.log("따라가기 종료");
  // 정지 명령 전송
  sendCommand('STOP');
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
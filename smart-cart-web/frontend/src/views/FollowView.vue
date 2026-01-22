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
            <div class="text-h5">연결 중...</div>
            <div class="text-subtitle-1 mt-2">IP: {{ jetsonIp }} (유선)</div>
          </div>
        </v-card>
      </div>

      <footer class="footer-section">
        <div class="footer-container">

          <v-btn
            class="footer-btn-follow"
            variant="outlined"
            :ripple="false"
            @pointerup.stop="goToProductList"
          >
            <div class="footer-btn-content">
              <div class="footer-icon-wrapper">
                <v-img :src="iconToList" alt="Search" class="footer-icon-follow"></v-img>
              </div>
              <div class="footer-text-follow">상품 목록 보기</div>
            </div>
          </v-btn>

          <v-btn
            class="footer-btn-list"
            :ripple="false"
            @pointerup.stop="stopFollowing"
          >
            <div class="footer-btn-content">
              <v-img :src="iconFinish" alt="Stop" class="footer-icon-list"></v-img>
              <div class="footer-text-list">팔로잉 중단</div>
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
import * as ROSLIB from 'roslib';

// Icon Imports
import iconToList from '@/assets/ToList.png';
import iconFinish from '@/assets/finish.png';
import { JETSON_IP, JETSON_ROS_PORT, JETSON_VIDEO_PORT } from '../config';

const router = useRouter();

// ==========================================
// 1. 설정 (Jetson 유선 LAN IP)
// ==========================================
const jetsonIp = JETSON_IP;
const jetsonVideoPort = JETSON_VIDEO_PORT;
const jetsonRosPort = JETSON_ROS_PORT;

const isConnected = ref(false);
const ros = ref(null);
const modeTopic = ref(null);

// ==========================================
// 2. 영상 스트리밍 URL
// ==========================================
const videoUrl = computed(() => {
  return `http://${jetsonIp}:${jetsonVideoPort}/stream?topic=/image_raw&type=mjpeg&quality=50`;
});

// ==========================================
// 3. ROS 연결 로직
// ==========================================
onMounted(() => {
  ros.value = new ROSLIB.Ros({
    url: `ws://${jetsonIp}:${jetsonRosPort}}`
  });

  ros.value.on('connection', () => {
    console.log('Connected to websocket server (ROS).');
    isConnected.value = true;
    initTopics();

    // 연결 성공 시 자동으로 FOLLOW 모드 시작 명령 전송
    setTimeout(() => {
      sendCommand('FOLLOW');
    }, 500);
  });

  ros.value.on('error', (error) => {
    console.warn('Error connecting to websocket server: ', error);
    isConnected.value = false;
  });

  ros.value.on('close', () => {
    console.log('Connection to websocket server closed.');
    isConnected.value = false;
  });
});

const initTopics = () => {
  modeTopic.value = new ROSLIB.Topic({
    ros: ros.value,
    name: '/robot/mode',
    messageType: 'std_msgs/String'
  });
};

const sendCommand = (modeStr) => {
  if (!modeTopic.value) {
    console.warn('ROS topic not initialized yet.');
    return;
  }
  const msg = new ROSLIB.Message({ data: modeStr });
  modeTopic.value.publish(msg);
  console.log(`Command sent to Jetson: ${modeStr}`);
};

// ==========================================
// 4. 버튼 이벤트 핸들러
// ==========================================
const goToProductList = () => {
  console.log("터치됨: 상품 목록 보기");
  sendCommand('STOP');
  router.push({ name: 'products' });
};

const stopFollowing = () => {
  console.log("터치됨: 팔로잉 중단");
  sendCommand('STOP');
  router.push({ name: 'products' });
};

onUnmounted(() => {
  if (ros.value) {
    ros.value.close();
  }
});
</script>

<style scoped>
/* [중요] 키오스크용 터치 설정 */
.kiosk-app {
  font-family: 'Pretendard', -apple-system, BlinkMacSystemFont, system-ui, Roboto, sans-serif;
  user-select: none; /* 텍스트 선택 방지 */
  touch-action: manipulation; /* 줌인 방지 및 터치 반응 최적화 */
  -webkit-user-drag: none; /* 이미지 드래그 방지 */
  overscroll-behavior: none; /* 스크롤 바운스 방지 */
}

.camera-frame {
  border: 4px solid #374151;
  box-shadow: 0 10px 15px -3px rgba(0, 0, 0, 0.1), 0 4px 6px -2px rgba(0, 0, 0, 0.05);
}

.footer-section {
  align-items: flex-start;
  background-color: #ffffff;
  border-top: 1px solid #f8fafc;
  display: flex;
  flex-direction: column;
  padding: 2.67vh 1.56vw;
  width: 100%;
  flex-shrink: 0;

  /* [중요] 레이어 강제 분리 및 최상단 배치 */
  position: relative;
  z-index: 9999;
  transform: translateZ(0); /* GPU 가속 레이어 생성 */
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

/* 상품 목록 보기 버튼 스타일 */
.footer-btn-follow {
  /* all: unset; 절대 금지 */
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

/* 팔로잉 중단 버튼 스타일 */
.footer-btn-list {
  /* all: unset; 절대 금지 */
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
<template>
  <v-app class="kiosk-app">
    <div class="d-flex flex-column fill-height bg-grey-lighten-5">
      
      <div class="d-flex flex-grow-1 align-center justify-center pa-6 overflow-hidden">
        
        <v-card 
          class="camera-frame rounded-xl elevation-3 d-flex align-center justify-center bg-black overflow-hidden"
          style="width: 100%; height: 100%; max-height: 80vh;"
        >
          <!-- Video Stream from ROS2 -->
          <img
            v-if="isConnected"
            :src="videoUrl"
            alt="Robot Camera Feed"
            style="width: 100%; height: 100%; object-fit: contain;"
          />

          <div v-if="!isConnected" class="position-absolute text-white text-center">
            <v-icon size="64" class="mb-2">mdi-wifi-off</v-icon>
            <div class="text-h5">연결 중...</div>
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
              <div class="footer-text-follow">상품 목록 보기</div>
            </div>
          </v-btn>

          <v-btn class="footer-btn-list" @click="stopFollowing">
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

const router = useRouter();

// ==========================================
// 1. 설정 (Jetson IP)
// ==========================================
const jetsonIp = '192.168.137.96'; // 실제 Jetson IP로 수정하세요
const isConnected = ref(false);
const ros = ref(null);
const modeTopic = ref(null);

// web_video_server를 통한 MJPEG 스트림 URL
// 현재는 YOLO가 없으므로 raw 이미지를 봅니다.
// 나중에 YOLO를 다 짠 뒤에는 topic=/yolo_debug (또는 /yolo_overlay) 로 바꾸면 됩니다.
// ==========================================
const videoUrl = computed(() => {
  // web_video_server 기본 포트는 8080입니다.
  // usb_cam이 기본적으로 발행하는 토픽명은 '/image_raw' 입니다.
  return `http://${jetsonIp}:8080/stream?topic=/image_raw&type=mjpeg&quality=50`;
  //return `http://${jetsonIp}:8080/stream?topic=/yolo_debug&type=mjpeg`;
});

// =====================
onMounted(() => {
  // ROSBridge 연결
  ros.value = new ROSLIB.Ros({
    url: `ws://${jetsonIp}:9090`
  });

  ros.value.on('connection', () => {
    console.log('Connected to websocket server.');
    isConnected.value = true;
    initTopics();
    
    // 연결 시 FOLLOW 모드 명령 전송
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
    ros.value.close();
  }
});

const goToProductList = () => {
  sendCommand('STOP');
  router.push({ name: 'products' });
};

const stopFollowing = () => {
  sendCommand('STOP');
  router.push({ name: 'products' });
};

</script>

<style scoped>
.kiosk-app {
  font-family: 'Pretendard', -apple-system, BlinkMacSystemFont, system-ui, Roboto, sans-serif;
  user-select: none;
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

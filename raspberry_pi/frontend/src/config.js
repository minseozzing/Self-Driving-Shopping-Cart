export const API_URL = import.meta.env.VITE_API_URL;
export const JETSON_IP = import.meta.env.VITE_JETSON_IP;
export const JETSON_VIDEO_PORT = import.meta.env.VITE_JETSON_VIDEO_PORT;
export const JETSON_ROS_PORT = import.meta.env.VITE_JETSON_ROS_PORT;
export const TOSS_CLIENT_KEY = import.meta.env.VITE_TOSS_CLIENT_KEY;

// 백엔드 주소가 없거나 VITE_DEMO_MODE=true로 빌드된 경우(예: Cloudflare Pages 정적 데모)
// 실제 백엔드/ROS/RFID 하드웨어 없이 화면 흐름만 볼 수 있도록 mock 데이터/동작을 사용한다.
export const DEMO_MODE = import.meta.env.VITE_DEMO_MODE === 'true' || !API_URL;

export const MAP_INFO = {
  resolution: 0.005, // 0.05 / 10 (10x magnification)
  origin: [-4.0, -4.0, 0.0], // [x, y, z]
};
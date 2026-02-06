import * as ROSLIB from 'roslib';
import { JETSON_IP, JETSON_ROS_PORT } from '@/config';

class RosManager {
  constructor() {
    this.ros = null;
    this.isConnected = false;
    this.destinationTopic = null;
    this.modeTopic = null;
    this.poseTopic = null;
    this.poseCallback = null;
    this.statusListeners = []; // 여러 리스너를 저장할 배열

    // 싱글톤 인스턴스 초기화
    this.connect();
  }

  connect() {
    if (this.ros) return;

    this.ros = new ROSLIB.Ros({
      url: `ws://${JETSON_IP}:${JETSON_ROS_PORT}`
    });

    this.ros.on('connection', () => {
      console.log('Connected to ROS Bridge (9090)');
      this.isConnected = true;
      this.initTopics();
    });

    this.ros.on('error', (error) => {
      console.warn('Error connecting to ROS Bridge:', error);
      this.isConnected = false;
    });

    this.ros.on('close', () => {
      console.log('Connection to ROS Bridge closed.');
      this.isConnected = false;
      this.ros = null;

      // 끊어지면 3초 뒤 재연결 시도
      setTimeout(() => this.connect(), 3000);
    });
  }

  initTopics() {
    // 목적지 전송용 토픽 (기존 socket update_location 대체)
    // std_msgs/String 타입으로 JSON 데이터를 문자열로 변환
    this.destinationTopic = new ROSLIB.Topic({
      ros: this.ros,
      name: '/robot/destination',
      messageType: 'std_msgs/String'
    });

    // 모드 변경용 토픽 (FollowView에서 사용)
    this.modeTopic = new ROSLIB.Topic({
      ros: this.ros,
      name: '/robot/mode',
      messageType: 'std_msgs/String'
    });

    // 초기 위치 설정용 토픽 추가
    this.initPoseTopic = new ROSLIB.Topic({
      ros: this.ros,
      name: '/robot/set_init_pose',
      messageType: 'std_msgs/String'
    });

    // 상태 수신용 토픽 추가
    this.statusTopic = new ROSLIB.Topic({
      ros: this.ros,
      name: '/robot/status',
      messageType: 'std_msgs/String'
    });

    // 메시지 수신 시 콜백 실행
    this.statusTopic.subscribe((message) => {
      console.log(`[ROS Status] Received: ${message.data}`);
      this.statusListeners.forEach(callback => callback(message.data));
    });

    // [NEW] 현재 위치 수신용 토픽
    this.poseTopic = new ROSLIB.Topic({
      ros: this.ros,
      name: '/robot/current_pose',
      messageType: 'std_msgs/String'
    });

    this.poseTopic.subscribe((message) => {
      if (this.poseCallback) {
        try {
          const data = JSON.parse(message.data);
          this.poseCallback(data);
        } catch (e) {
          console.error('Failed to parse pose:', e);
        }
      }
    });
  }

  // 상태 변경 감지 콜백 등록
  onStatus(callback) {
    this.statusListeners.push(callback);
  }

  // [NEW] 위치 업데이트 콜백 등록
  onPoseUpdate(callback) {
    this.poseCallback = callback;
  }

  // 목적지 전송 함수
  sendDestination(locationData) {
    if (!this.isConnected || !this.destinationTopic) {
      console.warn('ROS not connected. Cannot send destination.');
      return;
    }

    // 기존 데이터 구조를 그대로 유지하되, JSON 문자열로 변환하여 전송
    const msg = new ROSLIB.Message({
      data: JSON.stringify(locationData)
    });

    this.destinationTopic.publish(msg);
    console.log('Published destination to /robot/destination:', locationData);
  }

  // 초기 위치 전송 함수
  sendInitialPose(x, y) {
    if (!this.isConnected || !this.initPoseTopic) {
      console.warn('ROS not connected. Cannot send initial pose.');
      return;
    }

    const msg = new ROSLIB.Message({
      data: JSON.stringify({ x: x, y: y })
    });

    this.initPoseTopic.publish(msg);
    console.log(`Published initial pose to /robot/set_init_pose: (${x}, ${y})`);
  }

  // 모드 변경 함수 (FollowView용)
  sendMode(modeStr) {
    if (!this.isConnected || !this.modeTopic) {
      console.warn('ROS not connected. Cannot send mode.');
      return;
    }
    const msg = new ROSLIB.Message({ data: modeStr });
    this.modeTopic.publish(msg);
    console.log(`Published mode to /robot/mode: ${modeStr}`);
  }
}

// 전역에서 하나의 인스턴스만 사용 (Singleton)
const rosManager = new RosManager();
export default rosManager;
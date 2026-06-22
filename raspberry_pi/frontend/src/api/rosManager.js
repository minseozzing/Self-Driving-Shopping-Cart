import * as ROSLIB from 'roslib';
import { JETSON_IP, JETSON_ROS_PORT, DEMO_MODE } from '@/config';

class RosManager {
  constructor() {
    this.ros = null;
    this.isConnected = false;
    this.destinationTopic = null;
    this.modeTopic = null;
    this.poseTopic = null;
    this.initPoseTopic = null;
    this.statusTopic = null;
    this.poseCallback = null;
    this.statusListeners = [];

    this.connect();
  }

  connect() {
    if (this.ros) return;

    // config.js 및 .env 설정을 기반으로 접속
    this.ros = new ROSLIB.Ros({
      url: `ws://${JETSON_IP}:${JETSON_ROS_PORT}`
    });

    this.ros.on('connection', () => {
      console.log(`✅ Connected to ROS Bridge (${JETSON_ROS_PORT})`);
      this.isConnected = true;
      this.initTopics();
    });

    this.ros.on('error', (error) => {
      console.warn('❌ Error connecting to ROS Bridge:', error);
      this.isConnected = false;
    });

    this.ros.on('close', () => {
      console.log('⚠️ Connection to ROS Bridge closed.');
      this.isConnected = false;
      this.ros = null;
      setTimeout(() => this.connect(), 3000);
    });
  }

  initTopics() {
    this.destinationTopic = new ROSLIB.Topic({
      ros: this.ros,
      name: '/robot/destination',
      messageType: 'std_msgs/String'
    });

    this.modeTopic = new ROSLIB.Topic({
      ros: this.ros,
      name: '/robot/mode',
      messageType: 'std_msgs/String'
    });

    this.initPoseTopic = new ROSLIB.Topic({
      ros: this.ros,
      name: '/robot/set_init_pose',
      messageType: 'std_msgs/String'
    });

    this.statusTopic = new ROSLIB.Topic({
      ros: this.ros,
      name: '/robot/status',
      messageType: 'std_msgs/String'
    });

    this.statusTopic.subscribe((message) => {
      console.log(`[ROS Status] Received: ${message.data}`);
      this.statusListeners.forEach(callback => callback(message.data));
    });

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

  onStatus(callback) {
    this.statusListeners.push(callback);
  }

  onPoseUpdate(callback) {
    this.poseCallback = callback;
  }

  /**
   * [수정] new ROSLIB.Message() 대신 객체 직접 전달 방식으로 변경
   * Vite의 의존성 최적화 에러를 피하기 위한 가장 안정적인 방식입니다.
   */
  sendDestination(locationData) {
    if (!this.isConnected || !this.destinationTopic) {
      console.warn('ROS not connected.');
      return;
    }

    // 객체 형태로 직접 발행
    this.destinationTopic.publish({
      data: JSON.stringify(locationData)
    });
    console.log('🚀 Published destination (Object Mode):', locationData);
  }

  sendInitialPose(x, y) {
    if (!this.isConnected || !this.initPoseTopic) return;

    this.initPoseTopic.publish({
      data: JSON.stringify({ x: x, y: y })
    });
    console.log(`📍 Published initial pose (Object Mode): (${x}, ${y})`);
  }

  sendMode(modeStr) {
    if (!this.isConnected || !this.modeTopic) return;

    this.modeTopic.publish({
      data: modeStr
    });
    console.log(`⚙️ Published mode (Object Mode): ${modeStr}`);
  }
}

/**
 * 백엔드/Jetson/RFID 없이 동작하는 데모용 ROS 매니저.
 * RosManager와 동일한 퍼블릭 인터페이스를 제공해 모든 View 코드를 그대로 사용할 수 있게 한다.
 */
class MockRosManager {
  constructor() {
    this.isConnected = false;
    this.statusListeners = [];
    this.poseCallback = null;
    this.currentPose = { x: 1.400, y: 1.46 }; // STOR-001 기본 위치
    this._travelTimer = null;

    setTimeout(() => {
      this.isConnected = true;
      console.log('✅ [DEMO] Mock ROS Bridge connected');
    }, 600);
  }

  onStatus(callback) {
    this.statusListeners.push(callback);
  }

  onPoseUpdate(callback) {
    this.poseCallback = callback;
  }

  _emitStatus(status) {
    console.log(`[DEMO][ROS Status] ${status}`);
    this.statusListeners.forEach((cb) => cb(status));
  }

  _emitPose(pose) {
    this.currentPose = pose;
    if (this.poseCallback) this.poseCallback(pose);
  }

  // payload: { command: 'navigate_waypoints', waypoints: [{ code, x, y, z, w }, ...] }
  sendDestination(locationData) {
    console.log('🚀 [DEMO] Published destination:', locationData);
    const waypoints = locationData?.waypoints;
    if (!Array.isArray(waypoints) || waypoints.length === 0) return;

    if (this._travelTimer) clearInterval(this._travelTimer);

    const path = [{ x: this.currentPose.x, y: this.currentPose.y }, ...waypoints.map((w) => ({ x: w.x, y: w.y }))];
    const stepsPerSegment = 8;
    const totalSteps = Math.max(1, (path.length - 1) * stepsPerSegment);
    const stepDelayMs = 4000 / totalSteps;

    let segmentIndex = 0;
    let stepIndex = 0;

    this._travelTimer = setInterval(() => {
      if (segmentIndex >= path.length - 1) {
        clearInterval(this._travelTimer);
        this._travelTimer = null;
        this._emitStatus('ARRIVED');
        return;
      }

      stepIndex += 1;
      const from = path[segmentIndex];
      const to = path[segmentIndex + 1];
      const t = stepIndex / stepsPerSegment;
      this._emitPose({
        x: from.x + (to.x - from.x) * t,
        y: from.y + (to.y - from.y) * t,
      });

      if (stepIndex >= stepsPerSegment) {
        segmentIndex += 1;
        stepIndex = 0;
      }
    }, stepDelayMs);
  }

  sendInitialPose(x, y) {
    console.log(`📍 [DEMO] Published initial pose: (${x}, ${y})`);
    this._emitPose({ x, y });
  }

  sendMode(modeStr) {
    console.log(`⚙️ [DEMO] Published mode: ${modeStr}`);
    if (modeStr === 'REGISTER') {
      setTimeout(() => this._emitStatus('REGISTER_DONE'), 1500);
    }
  }
}

const rosManager = DEMO_MODE ? new MockRosManager() : new RosManager();
export default rosManager;
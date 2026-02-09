import * as ROSLIB from 'roslib';
import { JETSON_IP, JETSON_ROS_PORT } from '@/config';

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
    this.connectionListeners = [];

    this.connect();
  }

  connect() {
    if (this.ros) return;

    this.ros = new ROSLIB.Ros({
      url: `ws://${JETSON_IP}:${JETSON_ROS_PORT}`
    });

    this.ros.on('connection', () => {
      console.log(`Connected to ROS Bridge (${JETSON_ROS_PORT})`);
      this.isConnected = true;
      this.connectionListeners.forEach((callback) => callback(true));
      this.initTopics();
    });

    this.ros.on('error', (error) => {
      console.warn('Error connecting to ROS Bridge:', error);
      this.isConnected = false;
      this.connectionListeners.forEach((callback) => callback(false));
    });

    this.ros.on('close', () => {
      console.log('Connection to ROS Bridge closed.');
      this.isConnected = false;
      this.connectionListeners.forEach((callback) => callback(false));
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
      this.statusListeners.forEach((callback) => callback(message.data));
    });

    this.poseTopic = new ROSLIB.Topic({
      ros: this.ros,
      name: '/robot/current_pose',
      messageType: 'std_msgs/String'
    });

    this.poseTopic.subscribe((message) => {
      if (!this.poseCallback) return;

      try {
        const data = JSON.parse(message.data);
        this.poseCallback(data);
      } catch (e) {
        console.error('Failed to parse pose:', e);
      }
    });
  }

  onStatus(callback) {
    this.statusListeners.push(callback);
    return () => {
      this.statusListeners = this.statusListeners.filter((cb) => cb !== callback);
    };
  }

  onConnectionChange(callback) {
    this.connectionListeners.push(callback);
    callback(this.isConnected);
    return () => {
      this.connectionListeners = this.connectionListeners.filter((cb) => cb !== callback);
    };
  }

  onPoseUpdate(callback) {
    this.poseCallback = callback;
  }

  sendDestination(locationData) {
    if (!this.isConnected || !this.destinationTopic) {
      console.warn('ROS not connected.');
      return;
    }

    this.destinationTopic.publish({
      data: JSON.stringify(locationData)
    });
    console.log('Published destination:', locationData);
  }

  sendInitialPose(x, y) {
    if (!this.isConnected || !this.initPoseTopic) return;

    this.initPoseTopic.publish({
      data: JSON.stringify({ x, y })
    });
    console.log(`Published initial pose: (${x}, ${y})`);
  }

  sendMode(modeStr) {
    if (!this.isConnected || !this.modeTopic) return;

    this.modeTopic.publish({
      data: modeStr
    });
    console.log(`Published mode: ${modeStr}`);
  }
}

const rosManager = new RosManager();
export default rosManager;

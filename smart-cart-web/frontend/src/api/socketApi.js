import { io } from 'socket.io-client';
import { JETSON_IP } from '@/config';

const socket = io(`http://${JETSON_IP}:5000`, {
  transports: ['websocket'],
  autoConnect: true,
});

export default socket;

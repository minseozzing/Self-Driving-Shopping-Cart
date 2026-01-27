import rclpy
from rclpy.node import Node
from sensor_msgs.msg import Image
from cv_bridge import CvBridge
from vision_msgs.msg import Detection2DArray, Detection2D
import cv2
import torch
import numpy as np
from ultralytics import YOLO
from torchreid.utils import FeatureExtractor
from insightface.app import FaceAnalysis

# 설정값
YOLO_MODEL = 'yolo11n.pt'
REID_MODEL = 'osnet_x0_25'
LOOSE_DIST_THRESHOLD = 0.70

class SmartYoloDetector(Node):
    def __init__(self):
        super().__init__('smart_yolo_detector')
        self.device = torch.device("cuda") if torch.cuda.is_available() else torch.device("cpu")
        self.bridge = CvBridge()

        # 1. 모델 로드
        self.yolo = YOLO(YOLO_MODEL)
        self.reid = FeatureExtractor(model_name=REID_MODEL, device=self.device.type, image_size=(256, 128))
        self.face_app = FaceAnalysis(providers=['CUDAExecutionProvider' if torch.cuda.is_available() else 'CPUExecutionProvider'])
        self.face_app.prepare(ctx_id=0, det_size=(320, 320))

        # 2. 상태 변수
        self.owner_gallery = []
        self.confirmed_yolo_id = -1

        # 3. ROS 통신
        self.sub = self.create_subscription(Image, '/camera/image_raw', self.image_callback, 10)
        self.pub = self.create_publisher(Detection2DArray, '/detections', 10)
        self.result_pub = self.create_publisher(Image, '/yolo_result', 10)

        self.get_logger().info('객체 인식 및 주인 식별 노드가 시작되었습니다.')

    def get_body_embedding(self, frame, box):
        x1, y1, x2, y2 = map(int, box)
        h, w, _ = frame.shape
        x1, y1, x2, y2 = max(0, x1), max(0, y1), min(w, x2), min(h, y2)
        crop = frame[y1:y2, x1:x2]
        if crop.size == 0: return None
        return self.reid(crop).cpu().detach().numpy()

    def image_callback(self, msg):
        frame = self.bridge.imgmsg_to_cv2(msg, desired_encoding='bgr8')
        
        # YOLO 트래킹 (사람 클래스 0번만 추출)
        results = self.yolo.track(frame, persist=True, classes=0, verbose=False, imgsz=320)
        boxes = results[0].boxes

        detection_array = Detection2DArray()
        detection_array.header = msg.header

        if boxes:
            for box in boxes:
                if box.id is None: continue
                
                obj_id = int(box.id)
                xyxy = box.xyxy[0].tolist()
                conf = float(box.conf[0])
                
                # 1. 일반 객체 인식 박스 그리기 (파란색)
                bx1, by1, bx2, by2 = map(int, xyxy)
                cv2.rectangle(frame, (bx1, by1), (bx2, by2), (255, 0, 0), 1)
                cv2.putText(frame, f"Person {obj_id}", (bx1, by1-5), 
                            cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 0, 0), 1)

#                # 2. 주인 매칭 로직
#                curr_body = self.get_body_embedding(frame, xyxy)
#                is_owner = False
#
#                if curr_body is not None:
#                    curr_body /= np.linalg.norm(curr_body)
#                    if len(self.owner_gallery) == 0:
#                        self.owner_gallery.append(curr_body)
#                        is_owner = True
#                    else:
#                        dists = [np.linalg.norm(g - curr_body) for g in self.owner_gallery]
#                        if min(dists) < LOOSE_DIST_THRESHOLD:
#                            is_owner = True

		# yolo_node.py 의 image_callback 부분 수정
                # 2. 주인 매칭 로직 (시뮬레이션용 완화)
                curr_body = self.get_body_embedding(frame, xyxy)
                is_owner = False

                # 갤러리가 비어있으면 특징 추출 성공 여부와 상관없이 첫 대상을 주인으로 등록
                if len(self.owner_gallery) == 0:
                    if curr_body is not None:
                        curr_body /= np.linalg.norm(curr_body)
                        self.owner_gallery.append(curr_body)
                    else:
                        # 특징 추출 실패해도 빈 데이터라도 넣어 일단 'Lock' 시킴
                        self.owner_gallery.append(np.zeros(512)) 
                    is_owner = True
                    self.get_logger().info("★★★ OWNER REGISTERED (First Person) ★★★")
                else:
                    if curr_body is not None:
                        curr_body /= np.linalg.norm(curr_body)
                        dists = [np.linalg.norm(g - curr_body) for g in self.owner_gallery]
                        if min(dists) < LOOSE_DIST_THRESHOLD:
                            is_owner = True

                # 3. 주인인 경우 특별 표시 (초록색 두꺼운 박스)
                if is_owner:
                    cv2.rectangle(frame, (bx1, by1), (bx2, by2), (0, 255, 0), 3)
                    cv2.putText(frame, "OWNER LOCKED", (bx1, by1-25), 
                                cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 0), 2)

                # 4. 모든 인식 정보를 토픽으로 발행
                det = Detection2D()
                det.bbox.center.position.x = float(box.xywh[0][0])
                det.bbox.center.position.y = float(box.xywh[0][1])
                det.bbox.size_x = float(box.xywh[0][2])
                det.bbox.size_y = float(box.xywh[0][3])
                # 주인 여부를 ID에 태워서 보냄 (임시 방편: 주인은 1000번대 ID 부여 등)
                det.id = str(obj_id + (1000 if is_owner else 0)) 
                detection_array.detections.append(det)

        # 최종 화면 발행
        self.pub.publish(detection_array)
        self.result_pub.publish(self.bridge.cv2_to_imgmsg(frame, encoding="bgr8"))

def main():
    rclpy.init()
    node = SmartYoloDetector()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()

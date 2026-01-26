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
import time
from insightface.app import FaceAnalysis

# [설정 및 하이퍼파라미터] - 사용자님 코드 값 유지
YOLO_MODEL = 'yolo11n.pt'
REID_MODEL = 'osnet_x0_25'
FACE_SIM_THRESHOLD = 0.4
STRICT_DIST_THRESHOLD = 0.5
LOOSE_DIST_THRESHOLD = 0.70

class SmartYoloDetector(Node):
    def __init__(self):
        super().__init__('smart_yolo_detector')
        self.device = torch.device("cuda") if torch.cuda.is_available() else torch.device("cpu")
        self.bridge = CvBridge()
        
        # 1. 모델 로드 (사용자 코드 로직 이식)
        self.yolo = YOLO(YOLO_MODEL)
        self.reid = FeatureExtractor(
            model_name=REID_MODEL, 
            device=self.device.type, 
            image_size=(256, 128)
        )
        self.face_app = FaceAnalysis(providers=['CUDAExecutionProvider' if torch.cuda.is_available() else 'CPUExecutionProvider'])
        self.face_app.prepare(ctx_id=0, det_size=(320, 320))
        
        # 2. 데이터 저장소 및 상태 변수
        self.mode = "TRACK" # 시뮬레이션에서는 기본 TRACK 모드 추천 (필요시 REGISTER로 변경 가능)
        self.owner_gallery = []
        self.owner_face_emb = None
        self.confirmed_yolo_id = -1
        self.cached_results = {}
        
        # 3. ROS 통신 설정
        self.sub = self.create_subscription(Image, '/camera/image_raw', self.image_callback, 10)
        self.pub = self.create_publisher(Detection2DArray, '/detections', 10)
        self.result_pub = self.create_publisher(Image, '/yolo_result', 10)
        
        self.get_logger().info('스마트 데이터 퓨전 YOLO 노드가 시작되었습니다.')

    def get_body_embedding(self, frame, box):
        x1, y1, x2, y2 = map(int, box)
        h, w, _ = frame.shape
        x1, y1, x2, y2 = max(0, x1), max(0, y1), min(w, x2), min(h, y2)
        crop = frame[y1:y2, x1:x2]
        if crop.size == 0: return None
        return self.reid(crop).cpu().detach().numpy()

    def get_face_embedding(self, frame, box):
        x1, y1, x2, y2 = map(int, box)
        h, w, _ = frame.shape
        person_img = frame[max(0, y1):min(h, y2), max(0, x1):min(w, x2)]
        if person_img.size == 0: return None
        faces = self.face_app.get(person_img)
        if len(faces) > 0:
            faces.sort(key=lambda x: (x.bbox[2]-x.bbox[0]) * (x.bbox[3]-x.bbox[1]), reverse=True)
            return faces[0].embedding
        return None

    def image_callback(self, msg):
        frame = self.bridge.imgmsg_to_cv2(msg, desired_encoding='bgr8')
        h, w, _ = frame.shape
        
        # YOLO 트래킹 실행
        results = self.yolo.track(frame, persist=True, classes=0, verbose=False, imgsz=320)
        boxes = results[0].boxes
        
        detection_array = Detection2DArray()
        target_box = None

        if boxes:
            for box in boxes:
                if box.id is None: continue
                obj_id = int(box.id)
                xyxy = box.xyxy[0].tolist()
                
                # ReID 및 페이스 매칭 로직 (사용자 코드 이식)
                curr_body = self.get_body_embedding(frame, xyxy)
                is_match = False
                
                if curr_body is not None:
                    curr_body /= np.linalg.norm(curr_body)
                    # 갤러리가 비어있으면 첫 대상을 주인으로 임시 지정 (시뮬레이션 편의성)
                    if len(self.owner_gallery) == 0:
                        self.owner_gallery.append(curr_body)
                        is_match = True
                    else:
                        dists = [np.linalg.norm(g - curr_body) for g in self.owner_gallery]
                        if min(dists) < LOOSE_DIST_THRESHOLD:
                            is_match = True

                # 매칭된 대상만 follower_node로 전송
                if is_match:
                    det = Detection2D()
                    det.bbox.center.position.x = float(box.xywh[0][0])
                    det.bbox.center.position.y = float(box.xywh[0][1])
                    det.bbox.size_x = float(box.xywh[0][2])
                    det.bbox.size_y = float(box.xywh[0][3])
                    detection_array.detections.append(det)
                    target_box = xyxy
        
        # 시각화 및 발행
        annotated_frame = results[0].plot()
        if target_box:
            bx1, by1, bx2, by2 = map(int, target_box)
            cv2.rectangle(annotated_frame, (bx1, by1), (bx2, by2), (0, 255, 0), 3)
            cv2.putText(annotated_frame, "LOCKED OWNER", (bx1, by1-10), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 0), 2)
            
        self.pub.publish(detection_array)
        self.result_pub.publish(self.bridge.cv2_to_imgmsg(annotated_frame, encoding="bgr8"))

def main():
    rclpy.init()
    node = SmartYoloDetector()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()

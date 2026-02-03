import numpy as np
from PIL import Image
import yaml
import os

def create_mart_map():
    map_name = "mart"
    resolution = 0.05
    width_m, height_m = 8.0, 8.0
    width_px, height_px = int(width_m / resolution), int(height_m / resolution)
    map_data = np.full((height_px, width_px), 254, dtype=np.uint8)
    origin_x, origin_y = 4.0, 4.0 

    def to_px(x, y):
        px = int((x + origin_x) / resolution)
        py = int((y + origin_y) / resolution)
        return px, py

    def draw_box(x1, y1, x2, y2, value=0):
        p1x, p1y = to_px(x1, y1)
        p2x, p2y = to_px(x2, y2)
        map_data[min(p1y, p2y):max(p1y, p2y), min(p1x, p2x):max(p1x, p2x)] = value

    # 메인 룸 (3.3m x 5.0m)
    x_min, x_max = -1.65, 1.65
    y_min, y_max = -2.5, 2.5
    t = 0.15 # 벽 두께

    # --- [1. 검은색 실선: 진짜 벽] ---
    draw_box(x_min-t, y_min-t, x_max+t, y_min) # 아래벽 (3.3m)
    draw_box(x_min-t, y_max, x_max+t, y_max+t) # 위벽 (3.3m)
    draw_box(x_min-t, y_min, x_min, y_max)     # 왼쪽벽 (5.0m)
    # 오른쪽 벽 상단 1.5m (y=2.5에서 1.5m 내려오면 y=1.0)
    draw_box(x_max, 1.0, x_max+t, 2.5) 

    # --- [2. 빨간색 실선: 가벽 (Keepout Zone)] ---
    # 오른쪽 진짜 벽 끝(1.0)에서 1.0m 내려온 지점(0.0)부터 1.03m 길이의 벽
    draw_box(x_max, -1.03, x_max+t, 0.0) 
    
    # 복도 가벽 (오른쪽으로 1.5m 연장, 총 높이 3.5m)
    cor_x_end = x_max + 1.5
    draw_box(x_max, 1.0, cor_x_end+t, 1.0+t)      # 복도 상단 가벽
    draw_box(x_max, -2.5-t, cor_x_end+t, -2.5)    # 복도 하단 가벽 (진짜 벽과 이어짐)
    draw_box(cor_x_end, -2.5, cor_x_end+t, 1.0)   # 복도 오른쪽 가벽 (3.5m 높이)

    # --- [3. 가구 배치] ---
    # 의자 (상/하단 0.47m)
    draw_box(x_min, 2.03, x_max, 2.5)
    draw_box(x_min, -2.5, x_max, -2.03)
    # 선반 (세로 0.34m x 0.72m, 도면 간격 반영)
    draw_box(-1.01, 0.44, -0.67, 1.16)   # 좌상
    draw_box(-1.01, -1.16, -0.67, -0.44) # 좌하
    draw_box(-0.03, 0.44, 0.31, 1.16)    # 우상
    draw_box(-0.03, -1.16, 0.31, -0.44)  # 우하

    # 저장
    img = Image.fromarray(np.flipud(map_data))
    img.save("mart.pgm")
    with open("mart.yaml", "w") as f:
        yaml.dump({'image': 'mart.pgm', 'mode': 'trinary', 'resolution': resolution, 
                   'origin': [-origin_x, -origin_y, 0.0], 'negate': 0, 
                   'occupied_thresh': 0.65, 'free_thresh': 0.196}, f)
    
    print("✅ 성공: 도면 치수와 가벽 설정이 완료된 mart.pgm 및 mart.yaml 파일이 생성되었습니다.")

if __name__ == '__main__':
    create_mart_map()

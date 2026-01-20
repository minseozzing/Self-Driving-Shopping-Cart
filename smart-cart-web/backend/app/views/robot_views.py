# app/views/robot_views.py
from flask import Blueprint, jsonify, request

robot_bp = Blueprint('robot', __name__, url_prefix='/robot')

@robot_bp.route('/move', methods=['POST'])
def move_robot():
    """
    로봇에게 이동 좌표 전송
    ---
    tags:
      - Robot Control
    parameters:
      - name: body
        in: body
        required: true
        schema:
          id: RobotMove
          properties:
            x:
              type: number
              description: 목적지 X 좌표
              default: 1.0
            y:
              type: number
              description: 목적지 Y 좌표
              default: 2.0
    responses:
      200:
        description: 명령 전송 성공
      400:
        description: 잘못된 요청 데이터
    """
    data = request.json
    # 여기서 WebSocket을 통해 Jetson으로 데이터 전송 로직 수행
    return jsonify({"status": "success", "target": data})
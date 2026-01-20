from flask import Blueprint, jsonify, request

mode_bp = Blueprint('mode', __name__)

@mode_bp.route('/follow', methods=['PATCH'])
def follow_mode():
    """
    사람 YOLO로 따라가기 모드
    URL: PATCH /mode/follow
    Description: 사람 따라가기 모드 활성화/비활성화
    """
    # TODO: 모드 토글 로직 구현
    return jsonify({"message": "follow mode endpoint"})

@mode_bp.route('/navigation', methods=['POST'])
def navigation_mode():
    """
    물건(위치) 선택에 따른 자율주행모드
    URL: POST /mode/navigation
    Param: location_id
    Description: 지정 위치까지 이동 (주차장 / 상품 위치)
    """
    # TODO: 자율주행 이동 로직 구현
    return jsonify({"message": "navigation mode endpoint"})

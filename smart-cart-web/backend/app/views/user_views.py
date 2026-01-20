from flask import Blueprint, jsonify

user_bp = Blueprint('user', __name__)

@user_bp.route('/<int:user_id>', methods=['GET'])
def get_user_info(user_id):
    """
    유저정보조회
    URL: GET /users/{user_id}
    Description: 로그인 / 쿠폰정보 확인 시 입력정보 일치여부 확인용
    """
    # TODO: 유저 정보 조회 로직 구현
    return jsonify({"user_id": user_id, "message": "user info endpoint"})

from flask import Blueprint, jsonify, request

auth_bp = Blueprint('auth', __name__)

@auth_bp.route('/login', methods=['POST'])
def login():
    """
    로그인
    URL: POST /auth/login
    Param: 사용자 정보
    Description: 사용자 정보를 입력하여 로그인한다.
    """
    # TODO: 로그인 로직 구현
    return jsonify({"message": "login endpoint"})
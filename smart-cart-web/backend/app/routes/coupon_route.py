from flask import Blueprint, jsonify

coupon_bp = Blueprint('coupon', __name__)

@coupon_bp.route('/<int:user_id>', methods=['GET'])
def get_user_coupons(user_id):
    """
    유저가 가지고 있는 쿠폰
    URL: GET /coupon/{user_id}
    Description: user_id에 따른 쿠폰 리스트
    """
    # TODO: 쿠폰 리스트 조회 로직 구현
    return jsonify({"user_id": user_id, "coupons": [], "message": "coupon list endpoint"})

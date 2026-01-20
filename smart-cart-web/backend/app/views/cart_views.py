from flask import Blueprint, jsonify, request

cart_bp = Blueprint('cart', __name__)

@cart_bp.route('/rent', methods=['POST'])
def rent_cart():
    """
    카트대여
    URL: POST /carts/rent
    Description: update (user_id 매핑, status='USED')
    """
    # TODO: 카트 대여 로직 구현
    return jsonify({"message": "cart rent endpoint"})

@cart_bp.route('/return', methods=['POST'])
def return_cart():
    """
    카트반납
    URL: POST /carts/return
    Description: update (user_id=NULL, status='WAITING'). 로그아웃은 카트 반납과 동시에 이루어짐.
    """
    # TODO: 카트 반납 로직 구현
    return jsonify({"message": "cart return endpoint"})

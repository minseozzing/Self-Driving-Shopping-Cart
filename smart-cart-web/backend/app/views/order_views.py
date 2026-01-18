from flask import Blueprint, jsonify

order_bp = Blueprint('order', __name__)

@order_bp.route('/', methods=['GET'])
def index():
    return jsonify({"message": "Order Blueprint"})

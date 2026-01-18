from flask import Blueprint, jsonify

product_bp = Blueprint('product', __name__)

@product_bp.route('/', methods=['GET'])
def index():
    return jsonify({"message": "Product Blueprint"})

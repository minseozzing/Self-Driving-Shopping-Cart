from flask import Blueprint, jsonify, request
from app.schemas.product_schema import product_schema, products_schema, categories_schema
from app.services import product_service

product_bp = Blueprint('product', __name__)

# 상품 조회
@product_bp.route('/', methods=['GET'])
def get_products():
    """
    상품 목록 조회
    파라미터값 없으면 전체 목록
    카테고리 기반
    검색어 기반
    """
    category_id = request.args.get('category_id', type=int)
    keyword = request.args.get('keyword', type=str)
    
    products = product_service.get_filtered_products(
        category_id=category_id, 
        search_keyword=keyword
    )
    
    return jsonify({
        "products": products_schema.dump(products), 
        "count": len(products)
    })

@product_bp.route('/<int:product_id>', methods=['GET'])
def get_product_byID(product_id):
    """상품 상세 조회, """
    product = product_service.get_product_by_id(product_id)
    return jsonify(product_schema.dump(product))

@product_bp.route('/categories', methods=['GET'])
def get_categories():
    """카테고리 조회"""
    categories = product_service.get_all_categories()
    return jsonify(categories_schema.dump(categories))

@product_bp.route('/recommend', methods=['POST'])
def recommend_products():
    """카트 ID, 해당 카트의 상품 목록을 받아 AI 추천 (장바구니 기반)"""
    data = request.json or {}
    cart_id = data.get('cart_id')
    product_ids = data.get('product_ids', [])
    
    if not cart_id:
        return jsonify({"error": "cart_id is required"}), 400
    
    recommendation = product_service.recommend_product_by_ai(product_ids)
    if not recommendation:
        return jsonify({"message": "추천 실패"}), 404
    
    return jsonify(product_schema.dump(recommendation))
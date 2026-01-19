from flask import Blueprint, request, jsonify, current_app
from sqlalchemy.sql.expression import func
from app.models import db, Product, Category
import random

# Blueprint 생성
product_bp = Blueprint('product', __name__, url_prefix='/products')

def get_full_image_url(relative_path):
    """
    DB에 저장된 상대 경로(/식품/사진.jpg)를 S3 전체 URL로 변환하는 헬퍼 함수
    """
    if not relative_path:
        return ""
    
    # 설정 가져오기
    bucket = current_app.config.get('AWS_BUCKET_NAME')
    region = current_app.config.get('AWS_REGION')
    
    if not bucket or not region:
        return relative_path # 설정이 없으면 DB 값 그대로 반환 (로컬 테스트용)

    # DB 경로의 맨 앞 슬래시('/') 제거 후 S3 Key로 사용
    object_key = relative_path.lstrip('/')
    
    return f"https://{bucket}.s3.{region}.amazonaws.com/{object_key}"

def serialize_product(product):
    """Product 모델 객체를 JSON 딕셔너리로 변환"""
    return {
        "id": product.product_id,
        "category_id": product.category_id,
        "name": product.product_name,
        "price": product.price,
        "image_url": get_full_image_url(product.image_url),
        "description": product.description,
        "amount": product.amount
    }

# --------------------------------------------------------------------------
# 1. 상품 목록 검색 (검색어 기준)
# URL: GET /products/search?keyword=신라면
# --------------------------------------------------------------------------
@product_bp.route('/search', methods=['GET'])
def search_products():
    keyword = request.args.get('keyword', '').strip()
    
    query = Product.query
    
    # 검색어가 있으면 필터링 (상품명 또는 설명에 포함된 경우)
    if keyword:
        search_filter = (Product.product_name.ilike(f'%{keyword}%')) | \
                        (Product.description.ilike(f'%{keyword}%'))
        query = query.filter(search_filter)
    
    products = query.all()
    
    return jsonify([serialize_product(p) for p in products])

# --------------------------------------------------------------------------
# 2. 카테고리별 상품 검색
# URL: GET /products/searchByCategory?category_id=1
# --------------------------------------------------------------------------
@product_bp.route('/searchByCategory', methods=['GET'])
def search_by_category():
    category_id = request.args.get('category_id')
    
    if not category_id:
        return jsonify({"error": "Category ID is required"}), 400
        
    # '전체 보기'(id=0) 처리는 프론트에서 0일 때 이 API를 안 부르거나, 
    # 여기서 0이면 전체 반환하도록 처리 (Vue 로직상 0은 '전체'이므로 분기 처리)
    if int(category_id) == 0:
        products = Product.query.all()
    else:
        products = Product.query.filter_by(category_id=category_id).all()
    
    return jsonify([serialize_product(p) for p in products])

# --------------------------------------------------------------------------
# 3. AI 추천 상품 (현재는 랜덤 1개 추천)
# URL: GET /products/recommend
# --------------------------------------------------------------------------
@product_bp.route('/recommend', methods=['GET'])
def recommend_product():
    # 추후 AI 알고리즘 적용 위치
    # 현재: DB에서 랜덤하게 1개의 상품을 가져옴
    
    # 방법 1: Python random 사용 (데이터가 적을 때 효율적)
    # all_products = Product.query.all()
    # if not all_products:
    #     return jsonify({})
    # random_product = random.choice(all_products)
    
    # 방법 2: DB 쿼리로 랜덤 정렬 (데이터가 많을 때 더 나음)
    random_product = Product.query.order_by(func.random()).first()
    
    if not random_product:
        return jsonify({"message": "추천할 상품이 없습니다."}), 404
        
    return jsonify(serialize_product(random_product))
from flask import Blueprint, request, jsonify, current_app
from sqlalchemy.sql.expression import func
from app.extensions import db
from app.models import Product, Category, Location

product_bp = Blueprint('product', __name__)

def get_image_url(image_filename):
    if not image_filename:
        return None
    # 로컬 static 폴더 기준
    return f"/static/{image_filename}"

def serialize_product(product):
    """Product 모델 객체를 JSON 딕셔너리로 변환"""
    return {
        "product_id": product.product_id,
        "category_id": product.category_id,
        "location_id": product.location_id,
        "product_name": product.product_name,
        "price": product.price,
        "image_url": get_image_url(product.image_url),
        "description": product.description,
        "amount": product.amount,
        "category_name": product.category.category_name if product.category else None
    }

# 전체 조회 : GET /products
@product_bp.route('/', methods=['GET'])
def get_products():
    page = request.args.get('page', 1, type=int)
    per_page = request.args.get('per_page', 10, type=int)
    
    pagination = Product.query.order_by(Product.product_id.desc()).paginate(
        page=page, per_page=per_page, error_out=False
    )
    
    products = pagination.items
    return jsonify({
        "products": [serialize_product(p) for p in products],
        "total": pagination.total,
        "pages": pagination.pages,
        "current_page": page
    })

# 상세 조회 : GET /products/{product_id}
@product_bp.route('/<int:product_id>', methods=['GET'])
def get_product(product_id):
    product = Product.query.get_or_404(product_id)
    return jsonify(serialize_product(product))

# 상품 등록 : POST /products
@product_bp.route('/', methods=['POST'])
def create_product():
    data = request.json
    
    # 필수 필드 확인
    required_fields = ['category_id', 'location_id', 'product_name', 'price']
    for field in required_fields:
        if field not in data:
            return jsonify({"error": f"'{field}' is required"}), 400

    new_product = Product(
        category_id=data['category_id'],
        location_id=data['location_id'],
        product_name=data['product_name'],
        price=data['price'],
        image_url=data.get('image_url'),
        description=data.get('description'),
        amount=data.get('amount', 0)
    )
    
    db.session.add(new_product)
    db.session.commit()
    
    return jsonify(serialize_product(new_product)), 201

# 상품 수정 : PUT /products/{product_id}
@product_bp.route('/<int:product_id>', methods=['PUT'])
def update_product(product_id):
    product = Product.query.get_or_404(product_id)
    data = request.json
    
    if 'category_id' in data:
        product.category_id = data['category_id']
    if 'location_id' in data:
        product.location_id = data['location_id']
    if 'product_name' in data:
        product.product_name = data['product_name']
    if 'price' in data:
        product.price = data['price']
    if 'image_url' in data:
        product.image_url = data['image_url']
    if 'description' in data:
        product.description = data['description']
    if 'amount' in data:
        product.amount = data['amount']
        
    db.session.commit()
    return jsonify(serialize_product(product))

# 상품 삭제 : DELETE /products/{product_id}
@product_bp.route('/<int:product_id>', methods=['DELETE'])
def delete_product(product_id):
    product = Product.query.get_or_404(product_id)
    db.session.delete(product)
    db.session.commit()
    return jsonify({"message": "Product deleted successfully"}), 200

# 상품 목록 검색 (검색어 기준) : GET /products/search?keyword=상품명
@product_bp.route('/search', methods=['GET'])
def search_products():
    keyword = request.args.get('keyword', '').strip()
    
    query = Product.query
    
    if keyword:
        search_filter = (Product.product_name.ilike(f'%{keyword}%')) | \
                        (Product.description.ilike(f'%{keyword}%'))
        query = query.filter(search_filter)
    
    products = query.all()
    return jsonify([serialize_product(p) for p in products])

# 카테고리별 상품 검색: GET /products/searchByCategory?category_id=1
@product_bp.route('/searchByCategory', methods=['GET'])
def search_by_category():
    category_id = request.args.get('category_id')
    
    if not category_id:
        return jsonify({"error": "Category ID is required"}), 400
        
    if int(category_id) == 0:
        products = Product.query.all()
    else:
        products = Product.query.filter_by(category_id=category_id).all()
    
    return jsonify([serialize_product(p) for p in products])

# AI 추천 상품 (랜덤 추천) : GET /products/recommend
@product_bp.route('/recommend', methods=['GET'])
def recommend_product():
    random_product = Product.query.order_by(func.random()).first()
    
    if not random_product:
        return jsonify({"message": "추천할 상품이 없습니다."}, 404)
        
    return jsonify(serialize_product(random_product))
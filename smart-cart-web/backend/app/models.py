from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()

class User(db.Model):
    __tablename__ = 'users'
    
    user_id = db.Column(db.BigInteger, primary_key=True, autoincrement=True)
    user_name = db.Column(db.String(50), nullable=False)
    login_id = db.Column(db.String(50), nullable=False, unique=True)
    password = db.Column(db.String(255), nullable=False)
    profile_image_url = db.Column(db.String(255))
    phone_number = db.Column(db.String(20))
    created_at = db.Column(db.TIMESTAMP, server_default=db.func.current_timestamp())

class Category(db.Model):
    __tablename__ = 'categories'
    
    category_id = db.Column(db.BigInteger, primary_key=True, autoincrement=True)
    category_name = db.Column(db.String(50), nullable=False)

class Location(db.Model):
    __tablename__ = 'locations'
    
    location_id = db.Column(db.BigInteger, primary_key=True, autoincrement=True)
    location_code = db.Column(db.String(20), nullable=False, unique=True)
    category = db.Column(db.String(20), nullable=False)
    pos_x = db.Column(db.Float, nullable=False)
    pos_y = db.Column(db.Float, nullable=False)

class LocationPath(db.Model):
    __tablename__ = 'location_paths'
    
    path_id = db.Column(db.BigInteger, primary_key=True, autoincrement=True)
    start_node_id = db.Column(db.BigInteger, db.ForeignKey('locations.location_id'), nullable=False)
    end_node_id = db.Column(db.BigInteger, db.ForeignKey('locations.location_id'), nullable=False)
    distance = db.Column(db.Float, nullable=False)

class Product(db.Model):
    __tablename__ = 'products'
    
    product_id = db.Column(db.BigInteger, primary_key=True, autoincrement=True)
    category_id = db.Column(db.BigInteger, db.ForeignKey('categories.category_id'), nullable=False)
    location_id = db.Column(db.BigInteger, db.ForeignKey('locations.location_id'), nullable=False)
    product_name = db.Column(db.String(100), nullable=False)
    price = db.Column(db.Integer, nullable=False)
    image_url = db.Column(db.String(255))
    description = db.Column(db.Text)
    amount = db.Column(db.Integer, default=0)

    category = db.relationship('Category', backref='products')
    location = db.relationship('Location', backref='products')

class Coupon(db.Model):
    __tablename__ = 'coupons'
    
    coupon_id = db.Column(db.BigInteger, primary_key=True, autoincrement=True)
    user_id = db.Column(db.BigInteger, db.ForeignKey('users.user_id'), nullable=False)
    coupon_name = db.Column(db.String(100), nullable=False)
    discount_amount = db.Column(db.Integer, nullable=False)
    is_used = db.Column(db.Boolean, default=False)
    expire_date = db.Column(db.DateTime)

class Cart(db.Model):
    __tablename__ = 'carts'
    
    cart_id = db.Column(db.BigInteger, primary_key=True, autoincrement=True)
    user_id = db.Column(db.BigInteger, db.ForeignKey('users.user_id'), nullable=True)
    status = db.Column(db.String(20), default='WAITING')

class Order(db.Model):
    __tablename__ = 'orders'
    
    order_id = db.Column(db.BigInteger, primary_key=True, autoincrement=True)
    user_id = db.Column(db.BigInteger, db.ForeignKey('users.user_id'), nullable=False)
    cart_id = db.Column(db.BigInteger, db.ForeignKey('carts.cart_id'), nullable=False)
    coupon_id = db.Column(db.BigInteger, db.ForeignKey('coupons.coupon_id'), nullable=True)
    total_price = db.Column(db.Integer, nullable=False)
    final_price = db.Column(db.Integer, nullable=False)
    ordered_at = db.Column(db.TIMESTAMP, server_default=db.func.current_timestamp())

class OrderItem(db.Model):
    __tablename__ = 'order_items'
    
    ordered_item_id = db.Column(db.BigInteger, primary_key=True, autoincrement=True)
    order_id = db.Column(db.BigInteger, db.ForeignKey('orders.order_id'), nullable=False)
    product_id = db.Column(db.BigInteger, db.ForeignKey('products.product_id'), nullable=False)
    quantity = db.Column(db.Integer, nullable=False)
    total_price = db.Column(db.Integer, nullable=False)

    product = db.relationship('Product')

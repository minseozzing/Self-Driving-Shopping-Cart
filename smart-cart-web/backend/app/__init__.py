from flask import Flask
from .config import Config
from .extensions import db, migrate, cors, swagger
from .errors import register_error_handlers

def create_app():
    app = Flask(__name__, static_folder='../static')
    app.config.from_object(Config)

    # Init extensions
    db.init_app(app)
    migrate.init_app(app, db)
    cors.init_app(app)
    swagger.init_app(app)

    # Register error handlers
    register_error_handlers(app)

    # Register Blueprints (Routes)
    from .routes.product_route import product_bp
    from .routes.cart_route import cart_bp
    from .routes.rfid_route import rfid_bp
    from .routes.s3_route import s3_bp
    from .routes.coupon_route import coupon_bp
    from .routes.user_route import user_bp
    
    app.register_blueprint(user_bp, url_prefix='/api/users')
    app.register_blueprint(product_bp, url_prefix='/api/products')
    app.register_blueprint(cart_bp, url_prefix='/api/carts')
    app.register_blueprint(rfid_bp, url_prefix='/api/rfid')
    app.register_blueprint(s3_bp, url_prefix='/api/s3')
    app.register_blueprint(coupon_bp, url_prefix='/api/coupon')

    return app

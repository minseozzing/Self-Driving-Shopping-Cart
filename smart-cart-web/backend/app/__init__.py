from flask import Flask
from flasgger import Swagger
from .views.auth_views import auth_bp
from flask_cors import CORS
from .config import Config
from .models import db

def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)
    swagger = Swagger(app)
    # Init extensions
    db.init_app(app)
    CORS(app) # Enable CORS for frontend communication

    # Register Blueprints (Views)
    from .views.auth_views import auth_bp
    from .views.product_views import product_bp
    from .views.mode_views import mode_bp
    from .views.user_views import user_bp
    from .views.coupon_views import coupon_bp
    from .views.cart_views import cart_bp

    app.register_blueprint(auth_bp, url_prefix='/api/auth')
    app.register_blueprint(product_bp, url_prefix='/api/products')
    app.register_blueprint(mode_bp, url_prefix='/api/mode')
    app.register_blueprint(user_bp, url_prefix='/api/users')
    app.register_blueprint(coupon_bp, url_prefix='/api/coupon')
    app.register_blueprint(cart_bp, url_prefix='/api/carts')

    return app

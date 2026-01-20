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
    from .views.order_views import order_bp
    from .views.robot_views import robot_bp

    app.register_blueprint(auth_bp, url_prefix='/api/auth')
    app.register_blueprint(product_bp, url_prefix='/api/products')
    app.register_blueprint(order_bp, url_prefix='/api/orders')
    app.register_blueprint(robot_bp, url_prefix='/api/robot')

    return app

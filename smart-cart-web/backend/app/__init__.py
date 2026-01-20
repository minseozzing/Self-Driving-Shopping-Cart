from flask import Flask
from .config import Config
from .extensions import db, migrate, cors, swagger, jwt
from .errors import register_error_handlers

def create_app():
    app = Flask(__name__, static_folder='../static')
    app.config.from_object(Config)

    # 1. JWT 초기화
    jwt.init_app(app)

    # 2. DB, Migrate, CORS 초기화
    db.init_app(app)
    migrate.init_app(app, db)
    cors.init_app(app)

    # ==========================================
    # [수정] Swagger 설정 (init_app 인자 에러 해결)
    # ==========================================
    swagger_config = {
        "headers": [],
        "specs": [
            {
                "endpoint": 'apispec_1',
                "route": '/apispec_1.json',
                "rule_filter": lambda rule: True,
                "model_filter": lambda tag: True,
            }
        ],
        "static_url_path": "/flasgger_static",
        "swagger_ui": True,
        "specs_route": "/apidocs/"
    }

    template = {
        "swagger": "2.0",
        "info": {
            "title": "Smart Cart API",
            "description": "SSAFY 스마트 카트 프로젝트 API 문서",
            "version": "1.0.0"
        },
        "securityDefinitions": {
            "Bearer": {
                "type": "apiKey",
                "name": "Authorization",
                "in": "header",
                "description": "JWT Authorization header using the Bearer scheme. Example: \"Bearer {token}\""
            }
        },
        "security": [
            {"Bearer": []}
        ]
    }

    # [핵심 변경 사항]
    # init_app() 안에 넣지 않고, app.config와 객체 속성으로 설정합니다.
    app.config['SWAGGER'] = swagger_config
    swagger.template = template
    swagger.init_app(app)
    # ==========================================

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
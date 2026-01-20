## 폴더 구조
my_flask_project/
├── run.py                 # (1) 실행 파일 (엔트리 포인트)
├── config.py              # (2) 설정 파일 (DB 주소, 시크릿 키 등)
├── .env                   # 환경변수 (비밀번호 등 민감정보)
├── requirements.txt       # 설치 패키지 목록
│
└── app/                   # 애플리케이션 핵심 로직 폴더
    ├── __init__.py        # (3) 앱 팩토리, DB/Marshmallow 초기화, ★Blueprint 등록★
    │
    ├── models/            # [DB 계층] 순수 데이터 구조
    │   ├── __init__.py
    │   ├── product.py     # Product 모델 클래스
    │   └── user.py
    │
    ├── schemas/           # [변환/검증 계층] ★Marshmallow 스키마 정의★
    │   ├── __init__.py
    │   └── product_schema.py # ProductSchema 정의
    │
    ├── services/          # [비즈니스 로직 계층] 실제 로직 수행
    │   ├── __init__.py
    │   └── product_service.py # DB 조회, 계산, 예외 처리 등
    │
    ├── routes/            # [API 컨트롤러 계층] ★Blueprint 정의 & 요청 분배★
    │   ├── __init__.py
    │   └── product_route.py  # @bp.route 작성, Schema/Service 호출
    │
    └── utils/             # 공통 유틸리티 (선택 사항)
        └── db_utils.py

## API명세서

[엔드포인트 (1)](%EC%97%94%EB%93%9C%ED%8F%AC%EC%9D%B8%ED%8A%B8%20(1)%202ec7577b272380009517c3456c49e43c.csv)

## DB 구조

-- (1) 회원 정보
CREATE TABLE users (
    user_id BIGINT AUTO_INCREMENT PRIMARY KEY COMMENT '회원번호',
    user_name VARCHAR(50) NOT NULL COMMENT '회원명',
    login_id VARCHAR(50) NOT NULL UNIQUE COMMENT '로그인아이디',
    password VARCHAR(255) NOT NULL COMMENT '비밀번호(암호화 권장)',
    profile_image_url VARCHAR(255) COMMENT '프로필 이미지 URL',
    phone_number VARCHAR(20) COMMENT '전화번호',
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP COMMENT '가입일'
);

-- (2) 카테고리 정보
CREATE TABLE categories (
    category_id BIGINT AUTO_INCREMENT PRIMARY KEY COMMENT '카테고리 번호',
    category_name VARCHAR(50) NOT NULL COMMENT '카테고리명(식품, 생활용품 등)'
);

-- (3) 위치 정보 (Node)
CREATE TABLE locations (
    location_id BIGINT AUTO_INCREMENT PRIMARY KEY COMMENT '위치정보 아이디',
    location_code VARCHAR(20) NOT NULL UNIQUE COMMENT '위치 코드 (PARK-001)',
    category VARCHAR(20) NOT NULL COMMENT '장소 분류(주차장, 진열대 등)',
    pos_x DOUBLE NOT NULL COMMENT 'X 좌표',
    pos_y DOUBLE NOT NULL COMMENT 'Y 좌표'
);

-- (4) 경로 정보 (Edge) - 다익스트라용 (추후 사용)
CREATE TABLE location_paths (
    path_id BIGINT AUTO_INCREMENT PRIMARY KEY,
    start_node_id BIGINT NOT NULL,
    end_node_id BIGINT NOT NULL,
    distance DOUBLE NOT NULL COMMENT '거리 가중치',
    FOREIGN KEY (start_node_id) REFERENCES locations(location_id),
    FOREIGN KEY (end_node_id) REFERENCES locations(location_id)
);

-- (5) 상품 정보
CREATE TABLE products (
    product_id BIGINT AUTO_INCREMENT PRIMARY KEY COMMENT '상품번호',
    category_id BIGINT NOT NULL COMMENT '카테고리 FK',
    location_id BIGINT NOT NULL COMMENT '진열 위치 FK',
    product_name VARCHAR(100) NOT NULL COMMENT '상품명',
    price INT NOT NULL COMMENT '상품가격',
    image_url VARCHAR(255) COMMENT '상품 이미지 URL',
    description TEXT COMMENT '상품설명',
    amount INT DEFAULT 0 COMMENT '재고수량',
    FOREIGN KEY (category_id) REFERENCES categories(category_id),
    FOREIGN KEY (location_id) REFERENCES locations(location_id)
);

-- (6) 쿠폰 정보
CREATE TABLE coupons (
    coupon_id BIGINT AUTO_INCREMENT PRIMARY KEY COMMENT '쿠폰번호',
    user_id BIGINT NOT NULL COMMENT '소유 회원 FK',
    coupon_name VARCHAR(100) NOT NULL COMMENT '쿠폰명',
    discount_amount INT NOT NULL COMMENT '할인금액',
    is_used BOOLEAN DEFAULT FALSE COMMENT '사용여부',
    expire_date DATETIME COMMENT '유효기간',
    FOREIGN KEY (user_id) REFERENCES users(user_id)
);

-- (7) 카트 정보
CREATE TABLE carts (
    cart_id BIGINT AUTO_INCREMENT PRIMARY KEY COMMENT '카트 번호(하드웨어 ID)',
    user_id BIGINT NULL COMMENT '사용 중인 회원(대기 시 NULL)',
    status VARCHAR(20) DEFAULT 'WAITING' COMMENT 'USED, WAITING, RETURN, ERROR',
    FOREIGN KEY (user_id) REFERENCES users(user_id)
);
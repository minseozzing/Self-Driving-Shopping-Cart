## 스마트 카트 Kiosk 웹 폴더 구조
```text
smart-cart-web/
├── backend/                        # [Server] Flask API + AWS + DB
│   ├── .env                        # 환경변수 (DB, AWS, JWT 등 - Git 제외)
│   ├── config.py                   # 환경 설정 로더
│   ├── requirements.txt            # 파이썬 의존성 패키지 목록
│   ├── run.py                      # 서버 실행 엔트리 포인트
│   ├── app/
│   │   ├── __init__.py             # App Factory & Blueprint 등록
│   │   ├── errors.py               # 전역 에러 핸들러
│   │   ├── extensions.py           # Flask 확장 (SQLAlchemy, CORS 등)
│   │   ├── models/                 # [DB] 데이터베이스 모델 (ORM)
│   │   │   ├── cart.py, coupon.py, location.py, park_info.py
│   │   │   ├── product.py, user.py
│   │   │   └── ...
│   │   ├── routes/                 # [API] URL 라우팅 (Controller)
│   │   │   ├── cart_route.py, coupon_route.py, location_route.py
│   │   │   ├── park_route.py, product_route.py, user_route.py
│   │   │   └── s3_route.py         # AWS S3 업로드 라우트
│   │   ├── schemas/                # [Schema] 데이터 검증 및 직렬화 (Marshmallow)
│   │   ├── services/               # [Service] 비즈니스 로직 핵심 구현
│   │   │   ├── cart_service.py, coupon_service.py, location_service.py
│   │   │   ├── park_service.py, product_service.py, user_service.py
│   │   │   └── s3_service.py       # AWS S3 연동 로직
│   │   └── utils/                  # [Utils] 공통 유틸리티
│   │       ├── image_utils.py      # 이미지 변환/처리
│   │       ├── response.py         # API 표준 응답 포맷
│   │       └── time.py             # 시간 관련 함수
│   └── smartcartDB/                # DB 초기화 및 샘플 데이터 SQL
│
└── frontend/                       # [Client] Vue 3 + Vuetify + Pinia
    ├── .env                        # 프론트엔드 환경변수 (API 주소, ROS IP 등)
    ├── package.json                # npm 의존성 목록
    ├── vite.config.js              # Vite 빌드 설정
    ├── index.html
    └── src/
        ├── main.js                 # Vue 앱 진입점
        ├── App.vue                 # 최상위 컴포넌트 (WebSocket 리스너 포함)
        ├── config.js               # 환경변수 로더 (Vite Env)
        ├── api/                    # [API] 백엔드 및 ROS 통신 모듈
        │   ├── index.js            # Axios 인스턴스 설정
        │   ├── locationApi.js      # 위치 정보 API
        │   ├── rosManager.js       # ROS Bridge (Websocket) 통신 매니저
        │   ├── productApi.js, orderApi.js, couponApi.js
        │   └── ...
        ├── assets/                 # 이미지, 아이콘 등 정적 리소스
        ├── components/             # 재사용 가능한 UI 컴포넌트
        │   └── common/             # 가상 키보드 등 공통 컴포넌트
        ├── router/                 # Vue Router (페이지 이동 설정)
        ├── store/                  # [State] Pinia 상태 관리
        │   ├── cart.js             # 장바구니 로직 (RFID 처리, 추천 등)
        │   └── user.js             # 사용자 세션 관리
        └── views/                  # [Page] 화면 단위 컴포넌트
            ├── HomeView.vue        # 메인 화면 (회원/비회원 선택)
            ├── LoginView.vue       # 로그인
            ├── ProductListView.vue # 상품 목록, 검색, 이동 명령
            ├── GuideView.vue       # 자율주행 안내 화면 (일시정지/재개)
            ├── CartView.vue        # 장바구니 확인
            ├── PaymentView.vue     # 결제 화면
            ├── FinishShopView.vue  # 쇼핑 종료 (반납함/주차장 이동 선택)
            ├── FollowView.vue      # 졸졸이(Follow) 모드 화면
            └── ThanksView.vue      # 종료 및 감사 인사 화면
```

---

## 프로젝트 실행 가이드 (AWS + Local)

### 사전 준비 (AWS 리소스)
코드를 실행하기 전, AWS 콘솔에서 아래 리소스가 준비되어 있어야 합니다.

1. **RDS (MySQL)**
   - 데이터베이스 생성 (`SMART_CART` 라는 이름의 DB 생성 권장)
   - **보안 그룹(Security Group)**: 개발환경(내 IP)에서 3306 포트 접속 허용 필수
   - **엔드포인트 주소** 복사해두기
2. **S3 버킷**
   - 이미지 업로드용 버킷 생성
   - **IAM 사용자**: S3 쓰기 권한이 있는 Access Key / Secret Key 준비
3. **DB 스키마 초기화**
   - MySQL Workbench나 DBeaver 같은 툴로 AWS RDS에 접속
   - `Smart_Cart_DB.sql` 내용을 실행하여 테이블 생성

## 라즈베리 파이 실행 가이드 (Target Device)

라즈베리 파이(또는 Jetson) 환경에서 키오스크 모드로 프로젝트를 실행하는 방법입니다. 모든 명령어는 **SSH 원격 접속** 상태에서 입력합니다.

---

### EC2 서버 접속 후 서버 실행하기

#### 1. 터미널에서 I14D201T.pem 파일 있는곳으로 이동 후 다음 명령어 입력
```bash
ssh -i "I14D201T.pem" ubuntu@i14d201.p.ssafy.io
```

#### 2. 이동 후 다음 명령어 입력
```bash
cd /home/ubuntu/server-app/smart-cart-web/backend
# 가상환경이 없다면 생성: python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python3 run.py
# 또는 백그라운드 실행 시 nohup python run.py > flask.log 2>&1 &
```

---

### 1. 사전 시스템 설정 (최초 1회)

프로젝트 실행에 필요한 Node.js(v20)와 브라우저를 설치합니다.

```bash
# 1. Node.js v20 설치
curl -fsSL https://deb.nodesource.com/setup_20.x | sudo -E bash -
sudo apt-get install -y nodejs

# 2. Chromium 브라우저 및 폰트 설정 설치
sudo apt update
sudo apt install chromium-browser fontconfig -y

```

### 2. 백엔드 설정 (Backend)

파이썬 가상환경을 생성하고 서버를 백그라운드에서 실행합니다.

```bash
cd ~/smart-cart-web/backend
backend 폴더 bash에서 열기

# 가상환경 생성 및 실행 (필수)
python3 -m venv venv
source venv/bin/activate

# 윈도우 환경이면
source venv/Scripts/activate

# 라이브러리 설치
pip install -r requirements.txt

# .env 설정 확인
# vi .env 또는 nano .env 명령어로 AWS 키와 DB 정보가 정확한지 확인하세요.

# 서버 백그라운드 실행 (로그는 flask.log에 저장)
nohup python run.py > flask.log 2>&1 &

```

### 3. 프론트엔드 설정 (Frontend)

Vue 의존성을 설치하고 서버를 백그라운드에서 실행합니다.

```bash
cd ~/smart_cart/frontend

# 의존성 설치
npm install
npm install vuetify @mdi/font
npm install socket.io-client

# 매우중요!!!!
npm install roslib@1.1.0

# 이미 깔려있다면
npm uninstall roslib
npm install roslib@1.1.0

# 가상 키보드 한글 라이브러리 설치
npm install hangul-js

# 서버 백그라운드 실행 (로그는 vue.log에 저장)
nohup npm run dev > vue.log 2>&1 &

```

## 4. 키오스크 화면 띄우기 (Display)

```bash
# 디스플레이 권한 설정 및 키오스크 실행
export DISPLAY=:0 && chromium --kiosk --password-store=basic http://localhost:5173

```

### 디스플레이 화면이 안 나올 때 !!

화면이 검게 나오거나 VNC 접속이 안 될 경우 아래 설정을 순서대로 시도하세요.

1. **그래픽 환경 변경 (필수):** `sudo raspi-config` → `Advanced Options` → `Wayland` → **`X11`** 선택 후 재부팅
2. **HDMI 포트:** 반드시 전원 단자 바로 옆 **0번 포트**에 연결
3. **해상도 고정:** `raspi-config` → `Display Options` → `Resolution`에서 **1080p** 고정

---

### 5. 종료 및 재실행 (Maintenance)

실행 중인 서버를 종료하려면 다음 명령어를 사용합니다.

```bash
# 백엔드(Python)와 프론트엔드(Node) 프로세스 강제 종료
pkill -f python
pkill -f node
pkill -f chromium

## 부록

### 윈도우 환경에서 로컬 서버 실행 및 웹 접속 방법

1. config.py DB URI 로컬 연결 부분으로 변경
2. Vue .env 설정 변경
    VITE_API_URL=http://i14d201.p.ssafy.io/api -> VITE_API_URL=http://localhost:5001/api
3. cmd창에서 서버 실행
   - backend 폴더로 이동
   - pip install -r requirements.txt
   - python3 run.py
4. npm run dev로 웹 실행.
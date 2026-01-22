## 스마트 카트 Kiosk 웹 폴더 구조
```text
S14P11D201/smart-cart-web/
├── backend/                        # [Server] Flask API + AWS + DB
│   ├── app/
│   │   ├── __init__.py             # App Factory (Flask 앱 생성)
│   │   ├── config.py               # AWS Key, DB URL 환경변수 설정
│   │   ├── models.py               # SQLAlchemy DB 모델 (User, Product...)
│   │   ├── services/               # [Service Layer] 비즈니스 로직
│   │   │   └── aws_s3.py           # ⭐ AWS S3 이미지 처리 로직
│   │   └── views/                  # [Controller Layer] API 엔드포인트
│   │       ├── __init__.py
│   │       ├── auth_views.py       # 로그인 API
│   │       ├── product_views.py    # 상품 조회 API (이미지 URL 반환)
│   │       ├── order_views.py      # 결제 처리 API
│   │       └── robot_views.py      # 젯슨 로봇 통신 API
│   │
│   ├── migrations/                 # DB 마이그레이션 관리
│   ├── requirements.txt            # python 라이브러리 (boto3, pymysql 등)
│   └── run.py                      # 서버 실행 진입점
│
└── frontend/                       # [Client] Vue 3 + Vuetify + Pinia
    ├── public/                     # favicon 등
    ├── src/
    │   ├── api/                    # [API] Axios 통신 함수 모음
    │   │   ├── index.js            # Axios 인스턴스 (Base URL 설정)
    │   │   ├── authApi.js
    │   │   ├── productApi.js
    │   │   └── orderApi.js
    │   │
    │   ├── assets/                 # 프론트엔드용 로컬 이미지/폰트
    │   │
    │   ├── components/             # [UI] 재사용 컴포넌트
    │   │   ├── auth/               # 로그인 관련 (LoginDialog.vue)
    │   │   ├── common/             # 공통 (Navbar, Keyboard)
    │   │   ├── product/            # 상품 (ProductCard, CategoryTabs)
    │   │   ├── cart/               # 장바구니 (CartItem, PaymentDialog)
    │   │   └── navigation/         # 안내 (RobotMap)
    │   │
    │   ├── views/                  # [Page] 실제 화면 (라우팅 대상)
    │   │   ├── HomeView.vue        # 메인 (로그인 진입)
    │   │   ├── ProductListView.vue # 상품 목록
    │   │   ├── GuideView.vue       # 물건/주차장까지 로봇 안내
    │   │   ├── FollowView.vue      # 사람 추적 모드
    │   │   ├── CartView.vue        # 장바구니 확인
    │   │   ├── FinishShopView.vue  # 쇼핑 종료 (카트 반납/주차장까지 이동)
    │   │   └── ThanksView.vue      # 카트 반납 시 감사 인사
    │   │
    │   ├── router/                 # vue-router (페이지 이동 설정)
    │   ├── store/                  # [State] Pinia 상태 관리
    │   │   ├── user.js             # 로그인 유저 정보
    │   │   └── cart.js             # 장바구니 데이터 (Session 대체)
    │   │
    │   ├── plugins/                # Vuetify 설정 파일
    │   ├── App.vue                 # 최상위 컴포넌트
    │   └── main.js                 # Vue 진입점
    │
    ├── .env                        # Vue 환경변수 (API 서버 주소 등)
    ├── vite.config.js              # Vite 빌드 설정
    └── package.json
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

# ⚠️ .env 설정 확인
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
npm install roslib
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
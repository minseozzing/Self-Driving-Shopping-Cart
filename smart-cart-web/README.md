## 스마트 카트 Kiosk 웹 폴더 구조

<<<<<<< HEAD
```
=======
```text
>>>>>>> 09ecc5b59fb718b504b22740f182d26102480fd9
SMART-CART/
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
    │   │   ├── common/             # 공통 (Navbar, Alert)
    │   │   ├── product/            # 상품 (ProductCard, CategoryTabs)
    │   │   ├── cart/               # 장바구니 (CartItem, PaymentDialog)
    │   │   └── navigation/         # 안내 (RobotMap)
    │   │
    │   ├── views/                  # [Page] 실제 화면 (라우팅 대상)
    │   │   ├── HomeView.vue        # 메인 (로그인 진입)
    │   │   ├── ProductListView.vue # 상품 목록
    │   │   ├── GuideView.vue       # 로봇 안내/따라가기
    │   │   ├── CartView.vue        # 장바구니 확인
    │   │   └── FinishShopView.vue  # 쇼핑 종료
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

### 1. 사전 준비 (AWS 리소스)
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

### 2. 백엔드 설정 (Flask)
터미널(backend 폴더)에서 진행:

```bash
cd backend

# 가상환경 생성 및 실행 (선택사항)
python -m venv venv
# Windows:
venv\Scripts\activate
# Mac/Linux:
source venv/bin/activate

# 라이브러리 설치
pip install -r requirements.txt
```

**환경 변수 설정 (`backend/.env`)**
파일을 열고 실제 AWS 정보로 값을 변경하세요.
```ini
DATABASE_URL=mysql+pymysql://<아이디>:<비밀번호>@<RDS엔드포인트주소>:3306/SMART_CART

AWS_ACCESS_KEY_ID=<S3_ACCESS_KEY>
AWS_SECRET_ACCESS_KEY=<S3_SECRET_KEY>
AWS_REGION=ap-northeast-2
AWS_BUCKET_NAME=<버킷이름>
```

**서버 실행**

  첫 번째 터미널에서 아래 명령어들을 순서대로 입력하세요.

  1. 폴더 이동
   1 cd backend 폴더 경로

  2. 가상환경 생성 및 실행
   1 python -m venv venv
   2 .\venv\Scripts\activate
  (성공 시 프롬프트 왼쪽에 `(venv)`라고 뜹니다)

  3. 라이브러리 설치

   1 pip install -r requirements.txt

  4. ⚠️ 중요: AWS 접속 정보 입력
  실제 작동 테스트를 위해서는 backend 폴더 안의 .env 파일을 수정해야 합니다.
   1 notepad .env
  메모장이 열리면, 가지고 계신 AWS RDS 엔드포인트와 S3 키를 입력하고 저장해주세요.
  (정보가 아직 없다면 일단 저장하지 않고 닫아도 서버는 켜지지만, DB 관련 기능은 에러가 납니다.)

  5. 서버 켜기

   python run.py
  > 성공 확인: Running on http://0.0.0.0:5000 메시지가 뜨면 성공입니다. (이 창은 끄지 마세요)

### 3. 프론트엔드 설정 (Vue 3)
새로운 터미널(frontend 폴더)에서 진행:

```bash
cd frontend

# 의존성 설치
npm install

# 개발 서버 실행
npm run dev
```

### 4. 접속 확인
브라우저에서 `http://localhost:5173` 접속
- 상단 메뉴 이동 확인 (라우팅 테스트)
- 백엔드 에러 로그가 없으면 AWS DB 연결 성공

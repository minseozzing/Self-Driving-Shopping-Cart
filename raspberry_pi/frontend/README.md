# Frontend (Kiosk UI)

스마트 카트 키오스크 프론트엔드(Vue) 문서입니다.

## 폴더 구조
```text
raspberry_pi/frontend/
├── .env
├── package.json
├── vite.config.js
├── index.html
└── src/
    ├── api/                        # 백엔드/ROS 통신 모듈
    ├── assets/                     # 이미지/아이콘
    ├── components/                 # UI 컴포넌트
    ├── router/                     # 라우팅
    ├── store/                      # Pinia 상태
    └── views/                      # 화면 단위 컴포넌트
```

## 사전 시스템 설정 (최초 1회)
```bash
curl -fsSL https://deb.nodesource.com/setup_20.x | sudo -E bash -
sudo apt-get install -y nodejs
sudo apt update
sudo apt install chromium-browser fontconfig -y
```

## 프론트엔드 실행
```bash
cd ~/S14P11D201/raspberry_pi/frontend
npm install
npm install vuetify @mdi/font
npm install socket.io-client
npm install roslib@1.1.0
npm install hangul-js
nohup npm run dev > vue.log 2>&1 &
```

## 키오스크 화면 실행
```bash
export DISPLAY=:0 && chromium --kiosk --password-store=basic http://localhost:5173
```

## 문제 발생 시
1. Wayland 대신 X11 사용 (`sudo raspi-config`)
2. HDMI 0번 포트 연결
3. 해상도 1080p 고정


## 실행 범위
- 이 문서는 **프론트엔드(UI)** 실행만 다룹니다.
- Jetson 런타임/ROS2 실행은 아래 문서를 사용하세요.
  - `jetson/orin_nano_runtime/README.md`
  - `jetson/ros2_ws/README.md`

## 연동 전 체크
1. 백엔드가 먼저 실행 중인지 확인 (`server/backend`)
2. 프론트 `.env`의 API/ROS 주소가 현재 장비 IP와 맞는지 확인
## 종료
```bash
pkill -f node
pkill -f chromium
```

## 데모(Cloudflare Pages) 배포
실제 백엔드/Jetson/RFID 하드웨어 없이 화면 흐름만 볼 수 있는 정적 데모용 배포다.
`.env.production`(이 폴더에 커밋되어 있음)에 `VITE_DEMO_MODE=true`가 설정되어 있어
`npm run build` 결과물은 자동으로 mock 데이터/ROS 시뮬레이션으로 동작한다.
(라즈베리파이의 실제 `.env`를 쓰는 `npm run dev` 워크플로에는 영향 없음.)

Cloudflare Pages 프로젝트 설정:
- Root directory: `raspberry_pi/frontend`
- Build command: `npm install && npm run build`
- Build output directory: `dist`

`public/_redirects`가 SPA 라우팅(새로고침/딥링크) 404를 방지한다.


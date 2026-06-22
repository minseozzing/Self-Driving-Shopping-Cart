// 데모(백엔드/하드웨어 없이 동작) 전용 고정 데이터.
// server/backend/smartcartDB/0.3/Smart_Cart_DataSample.sql, Smart_Cart_Graph_DataSample.sql의
// 실제 시드 데이터를 그대로 옮겨와, 데모에서도 실제 상품/이미지/맵/쿠폰/주차 정보가 보이게 한다.
// 이미지 파일은 server/backend/static/images를 그대로 복사한 public/static/images에서 서빙된다.

const LOCATIONS_RAW = [
  ['GATE-001', '출입구', 1.650, 0.51],
  ['GATE-002', '출입구', 1.650, -1.56],
  ['STOR-001', '카트보관함', 1.400, 1.46],
  ['SHELF-001', '진열대', -0.245, 1.60],
  ['SHELF-002', '진열대', -0.245, -1.55],
  ['SHELF-003', '진열대', -1.295, 0.83],
  ['SHELF-004', '진열대', -0.245, 0.83],
  ['SHELF-005', '진열대', 0.800, 0.83],
  ['SHELF-006', '진열대', -1.295, -0.77],
  ['SHELF-007', '진열대', -0.245, -0.77],
  ['SHELF-008', '진열대', 0.800, -0.77],
  ['PTH-001', '센터', -0.245, 0.03],
  ['PTH-002', '코너', -1.295, 1.60],
  ['PTH-003', '코너', 0.800, 1.60],
  ['PTH-004', '코너', -1.295, -1.55],
  ['PTH-005', '코너', 0.800, -1.55],
  ['PTH-006', '코너', -1.295, 0.03],
  ['PTH-007', '코너', 0.800, 0.03],
  ['PTH-008', '코너', 1.400, 0.51],
  ['PTH-009', '코너', 1.400, -1.56],
  ['PARK-001', '주차장', 2.250, 0.50],
  ['PARK-002', '주차장', 2.250, -0.20],
  ['PARK-003', '주차장', 2.250, -0.90],
  ['PARK-004', '주차장', 2.250, -1.60],
];

export const locations = LOCATIONS_RAW.map(([location_code, category, pos_x, pos_y]) => ({
  location_code,
  category,
  pos_x,
  pos_y,
}));

const locByCode = Object.fromEntries(locations.map((l) => [l.location_code, l]));

export const categories = [
  { category_id: 1, category_name: '식품' },
  { category_id: 2, category_name: '생활용품' },
  { category_id: 3, category_name: '문구완구' },
  { category_id: 4, category_name: '패션' },
  { category_id: 5, category_name: '디지털' },
];

let nextId = 1;
const mk = (category_id, product_name, price, image_url, code) => {
  const loc = locByCode[code];
  const id = nextId++;
  return {
    id,
    product_id: id,
    category_id,
    product_name,
    price,
    image_url,
    location: { location_code: code, pos_x: loc.pos_x, pos_y: loc.pos_y },
  };
};

export const products = [
  // 식품 - 가공/스낵 (SHELF-003)
  mk(1, 'CJ 햇반 210g', 1500, '/식품/CJ 햇반 210g.webp', 'SHELF-003'),
  mk(1, '농심 새우깡', 1200, '/식품/농심 새우깡.webp', 'SHELF-003'),
  mk(1, '농심 신라면 5입', 4500, '/식품/농심 신라면 5입.webp', 'SHELF-003'),
  mk(1, '동원 참치캔', 2500, '/식품/동원 참치캔.webp', 'SHELF-003'),
  mk(1, '비비고 왕교자', 9000, '/식품/비비고 왕교자.webp', 'SHELF-003'),
  mk(1, '스팸 클래식', 5500, '/식품/스팸 클래식.webp', 'SHELF-003'),
  mk(1, '오뚜기 3분 카레', 1800, '/식품/오뚜기 3분 카레.webp', 'SHELF-003'),
  mk(1, '오뚜기 진라면 매운맛 컵', 1100, '/식품/오뚜기 진라면 매운맛.webp', 'SHELF-003'),
  mk(1, '포카칩 오리지널', 1500, '/식품/포카칩 오리지널.webp', 'SHELF-003'),
  mk(1, '해찬들 쌈장', 4500, '/식품/해찬들 쌈장.webp', 'SHELF-003'),
  mk(1, '광천 파래김 16봉', 5500, '/식품/광천 파래김 16봉.webp', 'PTH-002'),
  mk(1, '현미녹차 50티백', 4000, '/식품/현미녹차 50티백.webp', 'PTH-002'),

  // 식품 - 신선/유제품 (SHELF-004)
  mk(1, '계란 30구', 8900, '/식품/계란 30구.webp', 'SHELF-004'),
  mk(1, '국내산 삼겹살 생고기', 15000, '/식품/국내산 삼겹살 생고기.webp', 'SHELF-004'),
  mk(1, '빙그레 바나나 우유', 1400, '/식품/빙그레 바나나우유.webp', 'SHELF-004'),
  mk(1, '서울우유 1L', 2800, '/식품/서울우유 1L.webp', 'SHELF-004'),
  mk(1, '신선한 상추', 1500, '/식품/신선한 상추.webp', 'SHELF-004'),

  // 식품 - 음료/주류 (SHELF-005)
  mk(1, '삼다수 2L', 1000, '/식품/삼다수 2L.webp', 'SHELF-005'),
  mk(1, '참이슬 후레쉬', 1300, '/식품/참이슬 후레쉬.webp', 'SHELF-005'),
  mk(1, '칠성 사이다 1.5L', 2500, '/식품/칠성사이다 1.5L.webp', 'SHELF-005'),
  mk(1, '카스 맥주 캔', 2000, '/식품/카스 맥주 캔.webp', 'SHELF-005'),
  mk(1, '코카콜라 1.5L', 2800, '/식품/코카콜라 1.5L.webp', 'SHELF-005'),

  // 생활용품 (SHELF-006, 일부 예외)
  mk(2, '고무장갑', 2000, '/생활용품/고무장갑.webp', 'SHELF-006'),
  mk(2, '다우니 섬유유연제', 8500, '/생활용품/다우니 섬유유연제.webp', 'SHELF-006'),
  mk(2, '물티슈 100매', 1500, '/생활용품/물티슈 100매.webp', 'SHELF-006'),
  mk(2, '주방세제 퐁퐁', 3500, '/생활용품/주방세제 퐁퐁.webp', 'SHELF-006'),
  mk(2, '지퍼백', 2500, '/생활용품/지퍼백.webp', 'SHELF-006'),
  mk(2, '칫솔 세트', 4000, '/생활용품/칫솔 세트.webp', 'SHELF-006'),
  mk(2, '크리넥스 두루마리 휴지', 18000, '/생활용품/크리넥스 두루마리 휴지.webp', 'SHELF-002'),
  mk(2, '페리오 치약', 1200, '/생활용품/페리오 치약.webp', 'SHELF-006'),
  mk(2, '일회용 나무젓가락 50입', 2500, '/생활용품/일회용 나무젓가락 50입.webp', 'PTH-003'),

  // 문구완구 (SHELF-007)
  mk(3, '둥근 가위', 1000, '/문구완구/둥근 가위.webp', 'SHELF-007'),
  mk(3, '모나미 볼펜', 500, '/문구완구/모나미 볼펜.webp', 'SHELF-007'),
  mk(3, '미니 레고 자동차', 9900, '/문구완구/미니 레고 자동차.webp', 'SHELF-007'),
  mk(3, '뽀로로 색연필', 4500, '/문구완구/뽀로로 색연필.webp', 'SHELF-007'),
  mk(3, '스케치북 8절', 1500, '/문구완구/스케치북 8절.webp', 'SHELF-007'),
  mk(3, '아모스 딱풀', 800, '/문구완구/아모스 딱풀.webp', 'SHELF-007'),
  mk(3, '캐릭터 필통', 5000, '/문구완구/캐릭터 필통.webp', 'SHELF-007'),
  mk(3, '클레이 점토', 3000, '/문구완구/클레이 점토.webp', 'SHELF-007'),

  // 패션 (SHELF-008)
  mk(4, '남성 기본 반팔티', 9900, '/패션/남성 기본 반팔티.webp', 'SHELF-008'),
  mk(4, '남성 런닝구', 5000, '/패션/남성 런닝구.webp', 'SHELF-008'),
  mk(4, '삼선 슬리퍼', 3500, '/패션/삼선 슬리퍼.webp', 'SHELF-008'),
  mk(4, '스포츠 양말', 2000, '/패션/스포츠 양말.webp', 'SHELF-008'),
  mk(4, '여성 수면바지', 7900, '/패션/여성 수면바지.webp', 'SHELF-008'),
  mk(4, '일회용 우비', 1000, '/패션/일회용 우비.webp', 'SHELF-008'),

  // 디지털 (SHELF-002)
  mk(5, 'AA 건전지', 2000, '/디지털/AA 건전지.webp', 'SHELF-002'),
  mk(5, 'AAA 건전지', 2000, '/디지털/AAA 건전지.webp', 'SHELF-002'),
  mk(5, 'C타입 충전 케이블', 4500, '/디지털/C타입 충전 케이블.webp', 'SHELF-002'),
  mk(5, '삼성 이어폰', 15000, '/디지털/삼성 이어폰.webp', 'SHELF-002'),
  mk(5, '휴대용 선풍기', 12000, '/디지털/휴대용 선풍기.webp', 'SHELF-002'),
];

// location_paths 시드 데이터 (로봇 주행 가능 경로)
export const mapGraph = {
  nodes: locations.reduce((acc, l) => {
    acc[l.location_code] = { x: l.pos_x, y: l.pos_y };
    return acc;
  }, {}),
  links: [
    { from: 'PTH-002', to: 'SHELF-001' },
    { from: 'SHELF-001', to: 'PTH-003' },
    { from: 'PTH-006', to: 'PTH-001' },
    { from: 'PTH-001', to: 'PTH-007' },
    { from: 'PTH-004', to: 'SHELF-002' },
    { from: 'SHELF-002', to: 'PTH-005' },
    { from: 'PTH-002', to: 'SHELF-003' },
    { from: 'SHELF-003', to: 'PTH-006' },
    { from: 'PTH-006', to: 'SHELF-006' },
    { from: 'SHELF-006', to: 'PTH-004' },
    { from: 'SHELF-001', to: 'SHELF-004' },
    { from: 'SHELF-004', to: 'PTH-001' },
    { from: 'PTH-001', to: 'SHELF-007' },
    { from: 'SHELF-007', to: 'SHELF-002' },
    { from: 'PTH-003', to: 'SHELF-005' },
    { from: 'SHELF-005', to: 'PTH-007' },
    { from: 'PTH-007', to: 'SHELF-008' },
    { from: 'SHELF-008', to: 'PTH-005' },
    { from: 'PARK-001', to: 'PARK-002' },
    { from: 'PARK-002', to: 'PARK-003' },
    { from: 'PARK-003', to: 'PARK-004' },
    { from: 'PARK-001', to: 'GATE-001' },
    { from: 'GATE-001', to: 'PTH-008' },
    { from: 'PARK-004', to: 'GATE-002' },
    { from: 'GATE-002', to: 'PTH-009' },
    { from: 'PTH-008', to: 'STOR-001' },
    { from: 'STOR-001', to: 'PTH-009' },
    { from: 'SHELF-005', to: 'PTH-008' },
    { from: 'PTH-007', to: 'PTH-008' },
    { from: 'SHELF-008', to: 'PTH-009' },
    { from: 'PTH-005', to: 'PTH-009' },
  ],
};

export const coupons = [
  { coupon_id: 1, coupon_name: '신규가입 2000원 쿠폰', discount_amount: 2000, expire_date: '2026-03-03', is_used: false },
  { coupon_id: 2, coupon_name: '2026 상반기 깜짝 할인 쿠폰', discount_amount: 5000, expire_date: '2026-06-30', is_used: false },
];

export const parkingCars = [
  { park_info_id: 1, car_number: '12가 3456', location: { location_code: 'PARK-001', pos_x: locByCode['PARK-001'].pos_x, pos_y: locByCode['PARK-001'].pos_y } },
  { park_info_id: 2, car_number: '34나 5678', location: { location_code: 'PARK-002', pos_x: locByCode['PARK-002'].pos_x, pos_y: locByCode['PARK-002'].pos_y } },
  { park_info_id: 3, car_number: '서울 30바 1234', location: { location_code: 'PARK-003', pos_x: locByCode['PARK-003'].pos_x, pos_y: locByCode['PARK-003'].pos_y } },
  { park_info_id: 4, car_number: '99허 9999', location: { location_code: 'PARK-004', pos_x: locByCode['PARK-004'].pos_x, pos_y: locByCode['PARK-004'].pos_y } },
];

export const demoUser = { user_id: 1, user_name: '테스트유저' };

// 데모(백엔드/하드웨어 없이 동작) 전용 고정 데이터.
// DEMO_MODE에서 src/api/index.js의 mock adapter가 이 데이터를 응답으로 사용한다.

export const categories = [
  { category_id: 1, category_name: '음료' },
  { category_id: 2, category_name: '간편식' },
  { category_id: 3, category_name: '과자/간식' },
  { category_id: 4, category_name: '생활용품' },
];

export const products = [
  { id: 1, product_id: 101, product_name: '콜라 1.5L', price: 3200, category_id: 1, image_url: '', location: { location_code: 'A1', pos_x: 0.5, pos_y: 0.5 } },
  { id: 2, product_id: 102, product_name: '물 2L', price: 1000, category_id: 1, image_url: '', location: { location_code: 'A2', pos_x: 1.5, pos_y: 0.5 } },
  { id: 3, product_id: 103, product_name: '오렌지주스 1L', price: 2500, category_id: 1, image_url: '', location: { location_code: 'D1', pos_x: -0.5, pos_y: 0.5 } },
  { id: 4, product_id: 104, product_name: '신라면 5입', price: 4500, category_id: 2, image_url: '', location: { location_code: 'B1', pos_x: 0.5, pos_y: -0.5 } },
  { id: 5, product_id: 105, product_name: '3분카레', price: 2000, category_id: 2, image_url: '', location: { location_code: 'B2', pos_x: 1.5, pos_y: -0.5 } },
  { id: 6, product_id: 106, product_name: '즉석 비빔밥', price: 5000, category_id: 2, image_url: '', location: { location_code: 'D2', pos_x: -0.5, pos_y: -0.5 } },
  { id: 7, product_id: 107, product_name: '감자칩', price: 1800, category_id: 3, image_url: '', location: { location_code: 'C1', pos_x: 0.5, pos_y: -1.5 } },
  { id: 8, product_id: 108, product_name: '초콜릿바', price: 1500, category_id: 3, image_url: '', location: { location_code: 'C2', pos_x: 1.5, pos_y: -1.5 } },
  { id: 9, product_id: 109, product_name: '화장지 30롤', price: 12000, category_id: 4, image_url: '', location: { location_code: 'E1', pos_x: -1.5, pos_y: 0.5 } },
  { id: 10, product_id: 110, product_name: '주방세제', price: 3500, category_id: 4, image_url: '', location: { location_code: 'E2', pos_x: -1.5, pos_y: -0.5 } },
];

const STOR_001 = { location_code: 'STOR-001', category: '카트보관함', pos_x: 1.400, pos_y: 1.46 };
const GATE_002 = { location_code: 'GATE-002', category: '게이트', pos_x: 1.650, pos_y: -1.56 };
const PARK_001 = { location_code: 'PARK-001', category: '주차장', pos_x: 2.000, pos_y: -2.50 };

export const locations = [
  STOR_001,
  GATE_002,
  PARK_001,
  ...products.map((p) => ({
    location_code: p.location.location_code,
    category: '진열대',
    pos_x: p.location.pos_x,
    pos_y: p.location.pos_y,
  })),
];

export const mapGraph = {
  nodes: locations.reduce((acc, loc) => {
    acc[loc.location_code] = { x: loc.pos_x, y: loc.pos_y };
    return acc;
  }, {}),
  links: [
    { from: 'STOR-001', to: 'A1' },
    { from: 'STOR-001', to: 'A2' },
    { from: 'STOR-001', to: 'D1' },
    { from: 'A1', to: 'A2' },
    { from: 'A1', to: 'D1' },
    { from: 'A1', to: 'B1' },
    { from: 'A2', to: 'B2' },
    { from: 'B1', to: 'B2' },
    { from: 'B1', to: 'C1' },
    { from: 'B2', to: 'C2' },
    { from: 'C1', to: 'C2' },
    { from: 'D1', to: 'D2' },
    { from: 'D1', to: 'E1' },
    { from: 'D2', to: 'E2' },
    { from: 'E1', to: 'E2' },
    { from: 'B1', to: 'D2' },
    { from: 'B2', to: 'GATE-002' },
    { from: 'C2', to: 'GATE-002' },
    { from: 'GATE-002', to: 'PARK-001' },
  ],
};

export const coupons = [
  { coupon_id: 1, coupon_name: '신규가입 5,000원 할인', discount_amount: 5000, expire_date: '2026-12-31', is_used: false },
  { coupon_id: 2, coupon_name: '첫구매 3,000원 할인', discount_amount: 3000, expire_date: '2026-12-31', is_used: false },
];

export const parkingCars = [
  { park_info_id: 1, car_number: '12가3456', location: { location_code: 'PARK-001', pos_x: PARK_001.pos_x, pos_y: PARK_001.pos_y } },
  { park_info_id: 2, car_number: '34나7890', location: { location_code: 'PARK-001', pos_x: PARK_001.pos_x, pos_y: PARK_001.pos_y } },
];

export const demoUser = { user_id: 1, user_name: '데모고객' };

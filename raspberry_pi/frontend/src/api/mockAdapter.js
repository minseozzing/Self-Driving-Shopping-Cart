// DEMO_MODE에서 사용하는 axios adapter. 실제 백엔드 없이 src/mocks/mockData.js를 기반으로
// 응답을 흉내내, productApi/locationApi/couponApi/orderApi/store(navigation,user) 등
// 기존 호출부를 전혀 수정하지 않고도 동작하게 한다.
import { categories, products, locations, mapGraph, coupons, parkingCars, demoUser } from '@/mocks/mockData';

const delay = (ms) => new Promise((resolve) => setTimeout(resolve, ms));

const respond = (config, data) => ({
  data,
  status: 200,
  statusText: 'OK',
  headers: {},
  config,
});

const parseBody = (data) => {
  if (!data) return {};
  if (typeof data === 'string') {
    try {
      return JSON.parse(data);
    } catch {
      return {};
    }
  }
  return data;
};

export async function mockAdapter(config) {
  await delay(150);

  const method = (config.method || 'get').toLowerCase();
  const url = (config.url || '').replace(/\/+$/, '') || '/';
  const params = config.params || {};
  const body = parseBody(config.data);

  if (method === 'get' && url === '/products') {
    return respond(config, { products });
  }

  if (method === 'get' && url === '/products/categories') {
    return respond(config, categories);
  }

  if (method === 'post' && url === '/products/recommend') {
    const excludeIds = (body.product_ids || []).map(String);
    const candidate = products.find((p) => !excludeIds.includes(String(p.product_id))) || products[0];
    return respond(config, candidate);
  }

  if (method === 'get' && /^\/products\/\d+$/.test(url)) {
    const id = url.split('/').pop();
    const product = products.find((p) => String(p.product_id) === id) || null;
    return respond(config, product);
  }

  if (method === 'get' && url === '/locations') {
    if (params.location_code) {
      const loc = locations.find((l) => l.location_code === params.location_code) || null;
      return respond(config, loc);
    }
    if (params.category) {
      const matched = locations.filter((l) => l.category === params.category);
      return respond(config, matched);
    }
    return respond(config, locations);
  }

  if (method === 'get' && url === '/map') {
    return respond(config, mapGraph);
  }

  if (method === 'get' && /^\/coupons\/\d+$/.test(url)) {
    return respond(config, { coupons });
  }

  if (method === 'post' && /^\/coupons\/use\/\d+$/.test(url)) {
    return respond(config, { success: true });
  }

  if (method === 'get' && url === '/parking/search') {
    const query = String(params.car_number || '');
    const matched = query ? parkingCars.filter((c) => c.car_number.includes(query)) : [];
    return respond(config, matched);
  }

  if (method === 'post' && url === '/users/login') {
    if (!body.login_id || !body.password) {
      return Promise.reject(new Error('아이디/비밀번호를 입력해주세요.'));
    }
    return respond(config, {
      data: { access_token: 'demo-token', user_name: body.login_id, user_id: demoUser.user_id },
    });
  }

  if (method === 'get' && url === '/users/me') {
    return respond(config, { data: demoUser });
  }

  console.warn(`[DEMO_MODE] Unhandled mock request: ${method.toUpperCase()} ${url}`);
  return respond(config, null);
}

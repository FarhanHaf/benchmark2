// Same as steady-100.js but change target to 500
import http from 'k6/http';
import { check, sleep } from 'k6';

export let options = {
  stages: [
    { duration: '1m', target: 500 },
    { duration: '3m', target: 500 },
    { duration: '1m', target: 0 },
  ],
  thresholds: {
    http_req_duration: ['p(95)<1000'],
    http_req_failed: ['rate<0.01'],
  },
};

const BASE_URL = __ENV.TARGET_URL;

export default function () {
  let rand = Math.random();
  
  if (rand < 0.5) {
    let res = http.get(`${BASE_URL}/api/data?limit=100`);
    check(res, {
      'status is 200': (r) => r.status === 200,
      'has data': (r) => {
        try {
          return JSON.parse(r.body).data !== undefined;
        } catch (e) {
          return false;
        }
      },
    });
  } else if (rand < 0.65) {
    let payload = JSON.stringify({
      name: `User ${__VU}_${__ITER}`,
      email: `user_${__VU}_${__ITER}@test.com`,
    });
    
    let res = http.post(`${BASE_URL}/api/data`, payload, {
      headers: { 'Content-Type': 'application/json' },
    });
    
    check(res, { 'write status is 200': (r) => r.status === 200 });
  } else if (rand < 0.8) {
    let payload = JSON.stringify({
      name: `User Updated ${__VU}_${__ITER}`,
      email: `user_updated_${__VU}_${__ITER}@test.com`,
    });
    
    let res = http.put(`${BASE_URL}/api/data?id=${__ITER}`, payload, {
      headers: { 'Content-Type': 'application/json' },
    });
    
    check(res, { 'update status is 200': (r) => r.status === 200 });
  } else if (rand < 0.9) {
    let res = http.del(`${BASE_URL}/api/data?id=${__ITER}`);
    
    check(res, { 'delete status is 200': (r) => r.status === 200 });
  } else {
    let res = http.get(`${BASE_URL}/api/compute?n=30`);
    check(res, { 'compute status is 200': (r) => r.status === 200 });
  }
  
  sleep(1);
}

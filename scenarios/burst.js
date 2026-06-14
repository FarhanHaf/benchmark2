import http from 'k6/http';
import { check, sleep } from 'k6';

export let options = {
  stages: [
    { duration: '10s', target: 1000 },
    { duration: '2m', target: 1000 },
    { duration: '30s', target: 0 },
  ],
};

const BASE_URL = __ENV.TARGET_URL;

export default function () {
  let res = http.get(`${BASE_URL}/api/data?limit=100`);
  check(res, { 'status is 200': (r) => r.status === 200 });
  sleep(1);
}

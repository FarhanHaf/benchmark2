import http from 'k6/http';
import { sleep } from 'k6';

export let options = {
  duration: '40s',
  vus: 50,
};

const BASE_URL = __ENV.TARGET_URL;

export default function () {
  http.get(`${BASE_URL}/api/data?limit=50`);
  sleep(1);
}

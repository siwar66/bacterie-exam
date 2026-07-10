import http from 'k6/http';
import { check } from 'k6';

export const options = {
  stages: [
    { duration: '10s', target: 5 },   
    { duration: '30s', target: 5 },   
    { duration: '10s', target: 0 },   
  ],
};

export default function () {
  // je test page principale
  const res = http.get('http://192.168.49.2:32500');

  
  check(res, {
    'status est 200': (r) => r.status === 200,
    'page contient Bactérie': (r) => r.body.includes('Bact'),
  });

  // je test transition hypertrophie
  const transition = http.post('http://192.168.49.2:32500/transition',
    { etat: 'hypertrophie' }
   );

  check(transition, {
    'transition status 200': (r) => r.status === 200,
  });
}
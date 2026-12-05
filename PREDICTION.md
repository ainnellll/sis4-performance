# Prediction (written BEFORE running the load test)

Written on: 2026-12-05, 19:30 (UTC+5)

> Commit and push this file before the first load test run, so that the commit time
> shows the prediction was made before the measurement.

## My numbers

```
Server capacity:   100 req/s
Per user:          0.93 req/s
Users at the knee: 108
```

## How I calculated it

- Workers (WORKERS): 8
- Work time of `GET /items`: 0.05 s, of `GET /items/<id>`: 0.15 s
- Workload mix: 7 : 3 (70 % list, 30 % detail)
- Average work time of one request = 0.7 × 0.05 + 0.3 × 0.15 = 0.035 + 0.045 = 0.08 s
- Server capacity = WORKERS / average work time = 8 / 0.08 = 100 req/s
- Think time average = 1.0 s; response time at low load = 0.08 s
  -> one user makes 1 / (think time + response time) = 1 / (1.0 + 0.08) = 0.93 req/s
- Users at the knee = capacity / per-user rate = 100 / 0.93 ≈ 108
  (Little's Law: L = λ × W)
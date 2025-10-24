# Metrics

Parses replayed CSV or live Prometheus /metrics to compute:
- p50/p95/p99 latency (ms)
- jitter (stddev)
- drop/dup rate (from seq gaps)

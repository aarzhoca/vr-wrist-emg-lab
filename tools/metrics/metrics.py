import sys, statistics as st, csv, re, requests
# Minimal stub: fetch Prometheus metrics and print latency stats
def main():
    url = 'http://localhost:9090/metrics'
    text = requests.get(url, timeout=2.0).text
    vals = []
    for line in text.splitlines():
        if line.startswith('emg_pipeline_latency_ms_sum'):
            pass
        m = re.match(r'emg_pipeline_latency_ms_bucket\{le="([^"]+)"\}\s+(\d+)', line)
        # In a full implementation we would parse histogram buckets.
    print("Latency histogram available at /metrics (Prometheus).")
if __name__ == '__main__':
    main()

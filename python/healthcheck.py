#!/usr/bin/env python3
import argparse, time, statistics, requests

def main():
    ap = argparse.ArgumentParser(description="Simple ALB healthcheck latency sampler")
    ap.add_argument("url", help="http(s)://... endpoint")
    ap.add_argument("--samples", type=int, default=30)
    ap.add_argument("--timeout", type=float, default=3.0)
    args = ap.parse_args()

    latencies = []
    errors = 0
    for _ in range(args.samples):
        t0 = time.perf_counter()
        try:
            r = requests.get(args.url, timeout=args.timeout)
            ok = (200 <= r.status_code < 300)
        except Exception:
            ok = False
        t1 = time.perf_counter()
        lat = t1 - t0
        latencies.append(lat)
        if not ok:
            errors += 1
        time.sleep(0.1)

    p95 = statistics.quantiles(latencies, n=20)[18] if len(latencies) >= 20 else max(latencies)
    err_pct = (errors / args.samples) * 100.0
    print(f"samples={args.samples} p95={p95:.3f}s error_rate={err_pct:.1f}%")

if __name__ == "__main__":
    main()

#!/usr/bin/env python3
import argparse, datetime as dt, json

def parse_ts(line):
    try:
        # Expect ISO8601 at start, else now
        return dt.datetime.fromisoformat(line.split()[0].replace("Z",""))
    except Exception:
        return dt.datetime.utcnow()

def main():
    ap = argparse.ArgumentParser(description="Summarize errors per minute from log file")
    ap.add_argument("path")
    ap.add_argument("--needle", default=" 5", help="pattern to match (default: ' 5' to catch 5xx)")
    args = ap.parse_args()

    counts = {}
    with open(args.path) as f:
        for line in f:
            if args.needle in line:
                ts = parse_ts(line).replace(second=0, microsecond=0)
                counts[ts] = counts.get(ts, 0) + 1
    print(json.dumps({k.isoformat(): v for k, v in sorted(counts.items())}, indent=2))

if __name__ == "__main__":
    main()

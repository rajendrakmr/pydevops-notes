#!/usr/bin/env python3
import psutil, sys, socket
from datetime import datetime

THRESH = {"cpu": 30, "mem": 30, "disk": 20}

def snapshot() -> dict:
    return {
        "cpu": psutil.cpu_percent(interval=1),
        "mem": psutil.virtual_memory().percent,
        "disk": psutil.disk_usage("/").percent,
    }

def main() -> int:
    s = snapshot()
    print(s)
    host = socket.gethostname()
    print(f"[{datetime.now():%F %T}] {host}", " ".join(f"{k}={v:.1f}%" for k, v in s.items()))
    alerts = [f"{k} {v:.1f}% > {THRESH[k]}%" for k, v in s.items() if v > THRESH[k]]
    for a in alerts:
        print("ALERT:", a, file=sys.stderr)
    return 1 if alerts else 0

if __name__ == "__main__":
    sys.exit(main())
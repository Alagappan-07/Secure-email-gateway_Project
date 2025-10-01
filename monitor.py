#!/usr/bin/env python3
import time

LOGFILES = ["seg1.log", "seg2.log"]

def read_logs():
    counts = {}
    for log in LOGFILES:
        try:
            with open(log) as f:
                lines = f.readlines()
                counts[log] = len(lines)
        except FileNotFoundError:
            counts[log] = 0
    return counts

if __name__ == "__main__":
    print("Monitoring SEG logs...")
    while True:
        counts = read_logs()
        print(f"seg1: {counts['seg1.log']} emails, seg2: {counts['seg2.log']} emails")
        time.sleep(5)

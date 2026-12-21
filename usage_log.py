#!/usr/bin/env python3
# status line: logs the weekly meter to ~/.claude/usage_log.csv and prints it
import json, sys, time, os
d = json.load(sys.stdin)
w = (d.get("rate_limits") or {}).get("seven_day") or {}
if "used_percentage" in w:
    with open(os.path.expanduser("~/.claude/usage_log.csv"), "a") as f:
        f.write(f"{time.strftime('%Y-%m-%d %H:%M')},{w['used_percentage']},{w.get('resets_at','')}\n")
    print(f"week {w['used_percentage']:.0f}%")

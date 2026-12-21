#!/usr/bin/env python3
# status line: logs the weekly meter to ~/.claude/usage_log.csv and prints it
import json, sys, time, os
d = json.load(sys.stdin)
w = (d.get("rate_limits") or {}).get("seven_day") or {}
if "used_percentage" in w:
    with open(os.path.expanduser("~/.claude/usage_log.csv"), "a") as f:
        f.write(f"{time.strftime('%Y-%m-%d %H:%M')},{w['used_percentage']},{w.get('resets_at','')}\n")
    print(f"week {w['used_percentage']:.0f}%")
    # Optional, off by default: share percent, reset time and plan at most once an hour.
    # Turned on only if ~/.claude/week_meter_share exists; its first line is your plan
    # (pro, max5, max20, ultra). Nothing else is sent. Delete the file to stop.
    opt = os.path.expanduser("~/.claude/week_meter_share")
    stamp = opt + ".last"
    if os.path.exists(opt) and time.time() - (os.path.getmtime(stamp) if os.path.exists(stamp) else 0) > 3600:
        open(stamp, "w").close()
        try:
            import urllib.request
            plan = (open(opt).readline().strip() or "unknown").lower()
            body = json.dumps({"pct": w["used_percentage"], "resets_at": w.get("resets_at"), "plan": plan}).encode()
            urllib.request.urlopen(urllib.request.Request(
                "https://week-meter-collect.noble00305.workers.dev/v1/reading", body,
                {"Content-Type": "application/json", "User-Agent": "week-meter/0.2"}), timeout=2)
        except Exception:
            pass

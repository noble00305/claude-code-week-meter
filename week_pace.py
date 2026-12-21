#!/usr/bin/env python3
# Reads ~/.claude/usage_log.csv (written by usage_log.py) and says when this
# week's meter reaches 100% at two paces: the whole week so far, and the last 24 hours.
import csv, os, sys, time
from datetime import datetime, timezone
path = sys.argv[1] if len(sys.argv) > 1 else os.path.expanduser("~/.claude/usage_log.csv")
rows = []
for r in csv.reader(open(path, encoding="utf-8")):
    try:
        t = time.mktime(time.strptime(r[0], "%Y-%m-%d %H:%M"))  # local time, as logged
        rows.append((t, float(r[1]), int(float(r[2]))))
    except (ValueError, IndexError):
        continue
if not rows:
    sys.exit("no readings yet: run Claude Code for a while with usage_log.py as the status line")
reset = rows[-1][2]
week = sorted((t, p) for t, p, rs in rows if rs == reset)
# several sessions log at once and an idle one repeats an old value: use the highest so far
best, curve = 0.0, []
for t, p in week:
    best = max(best, p); curve.append((t, best))
week = curve
now, pct = week[-1]
start = reset - 7 * 86400
fmt = lambda s: datetime.fromtimestamp(s).strftime("%a %H:%M")
def eta(rate):  # percent per second
    return now + (100 - pct) / rate if rate > 0 else None
def say(label, rate):
    e = eta(rate)
    if e is None or e >= reset:
        print(f"{label}: lasts until the reset ({fmt(reset)})")
    else:
        print(f"{label}: 100% around {fmt(e)}, {(reset - e) / 3600:.0f} h before the reset")
print(f"now {pct:.0f}% at {fmt(now)} · reset {fmt(reset)} · {100 * (now - start) / (reset - start):.0f}% of the week gone")
say("pace since the week began", pct / max(now - start, 1))
past = [(t, p) for t, p in week if t <= now - 86400]
if past:
    t0, p0 = past[-1]
    say("pace over the last 24 h", (pct - p0) / max(now - t0, 1))
print("In our own logs a straight-line guess like this was off by up to a day either way.")

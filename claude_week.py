#!/usr/bin/env python3
# What used up my Claude Code week? Reads local transcripts, prints 6 numbers.
import json, glob, os, sys, statistics as st
from datetime import datetime, timedelta, timezone
days = int(sys.argv[1]) if len(sys.argv) > 1 else 7
since = datetime.now(timezone.utc) - timedelta(days=days)
seen, ctx, models = {}, [], {}
for f in glob.glob(os.path.expanduser("~/.claude/projects/**/*.jsonl"), recursive=True):
    for line in open(f, encoding="utf-8", errors="ignore"):
        try: d = json.loads(line)
        except ValueError: continue
        m = d.get("message") or {}
        u, mid = m.get("usage"), m.get("id")
        if d.get("type") != "assistant" or not u or mid in seen: continue
        if m.get("model") == "<synthetic>": continue
        if datetime.fromisoformat(d["timestamp"].replace("Z", "+00:00")) < since: continue
        seen[mid] = u
        models[m.get("model")] = models.get(m.get("model"), 0) + 1
        ctx.append(u.get("input_tokens", 0) + u.get("cache_read_input_tokens", 0)
                   + u.get("cache_creation_input_tokens", 0))
tot = lambda k: sum(u.get(k, 0) for u in seen.values())
r, w, i, o = (tot(k) for k in ("cache_read_input_tokens",
    "cache_creation_input_tokens", "input_tokens", "output_tokens"))
n = len(seen) or 1
print(f"turns in last {days} days: {len(seen)}")
print(f"cache hit rate: {r / max(r + w + i, 1):.1%}")
print(f"median conversation size per turn: {st.median(ctx or [0]) / 1000:.0f}k tokens")
print(f"turns over 150k tokens: {sum(c > 150_000 for c in ctx) / n:.0%}")
print(f"weighted tokens per turn: {(i + 1.25 * w + 0.1 * r + 5 * o) / n / 1000:.1f}k")
print("turns by model:", ", ".join(f"{k} {v / n:.0%}" for k, v in sorted(models.items(), key=lambda x: -x[1])))

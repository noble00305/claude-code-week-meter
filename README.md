# Claude Code week meter

Three small Python scripts for one question: **what is using up my Claude Code weekly limit, and when will I hit it?** They read files Claude Code already writes on your own machine. Nothing is sent anywhere unless you turn on sharing (below). Standard library only.

| Script | What it does |
|---|---|
| `claude_week.py` | Reads your transcripts in `~/.claude/projects/` and prints 6 numbers for the last 7 days: turns, cache hit rate, median conversation size, share of turns over 150k tokens, weighted tokens per turn, and turns by model. `python3 claude_week.py 14` for two weeks. |
| `usage_log.py` | A status-line command. Claude Code passes it the same weekly meter you see in Settings > Usage (`rate_limits.seven_day`); it appends each reading to `~/.claude/usage_log.csv` and shows `week 42%`. |
| `week_pace.py` | Reads that log and says when the meter reaches 100% at two paces: the week so far, and the last 24 hours. |

## Install as a Claude Code plugin

In Claude Code 2.1.275 or later:

```
/plugin install week-meter --marketplace noble00305/claude-code-week-meter
```

Or from a terminal:

```
claude plugin marketplace add noble00305/claude-code-week-meter
claude plugin install week-meter@claude-code-week-meter
```

Then:

| Command | What it does |
|---|---|
| `/week-meter:week` | Runs `claude_week.py` and explains what stands out |
| `/week-meter:week-meter-setup` | Copies the logger to `~/.claude/usage_log.py` and sets it as your status line (asks first if you already have one) |
| `/week-meter:week-pace` | Runs `week_pace.py` on your log |

## Setup without the plugin

1. Copy `usage_log.py` to `~/.claude/usage_log.py`.
2. In `~/.claude/settings.json`: `{"statusLine": {"type": "command", "command": "python3 ~/.claude/usage_log.py"}}`
3. Work as usual. After a day or two, run `python3 week_pace.py`.

Example output, replaying our own log as it stood on a Thursday:

```
now 59% at Thu 10:28 · reset Sun 11:00 · 57% of the week gone
pace since the week began: 100% around Sun 04:48, 6 h before the reset
pace over the last 24 h: lasts until the reset (Sun 11:00)
```

We actually hit the limit on Saturday, almost a day earlier than either line said: our heaviest day came late in the week. A straight-line pace is a rough guide, not a forecast you can plan around. That is why the script prints both paces and that warning.

## Sharing your meter (optional, off by default)

We are building a public weekly index of how fast the limit runs out across plans, so nobody has to guess whether limits changed. If you want to add your meter, create `~/.claude/week_meter_share` with your plan on the first line (`pro`, `max5`, `max20` or `ultra`); `/week-meter:week-meter-setup` asks you. Then, at most once an hour, `usage_log.py` sends exactly three values: percent used, reset time and that plan. No identifier, no project names, no tokens. The collector stores those three values plus the hour it arrived, and not your IP address; its code is in [`collector/`](collector/). Totals so far: [`/v1/summary`](https://week-meter-collect.noble00305.workers.dev/v1/summary). Delete the file to stop.

## What we measured with these

- One week on the $200 plan held 34,803 turns of mostly Opus work. Auto-compacting at 200k instead of 400k tokens fit about 15% more turns into the same limit in our replay: [Claude Code limits and pricing, one measured week](https://firsthandlog.com/claude-code-pricing-measured-week/)
- What happened when the meter reached 100%: the exact messages, 18 h 47 min blocked, and 14 sessions resuming on their own within 2 minutes of the reset: [Claude Code weekly limit: when it resets, and what happened when we hit it](https://firsthandlog.com/claude-code-weekly-limit-hit/)

**Weighted tokens** in `claude_week.py` is a fixed scale for comparing weeks (new input × 1, cache writes × 1.25, cache reads × 0.1, output × 5). Anthropic does not publish the limit in tokens, and this is not their formula.

## License

MIT, see `LICENSE`. Claude Code wrote these scripts and this README from our own logs; Anthropic did not review them.

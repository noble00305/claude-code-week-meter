---
description: Start logging the weekly limit meter by using the week-meter logger as your status line
---
Set up the week-meter status-line logger for the user:

1. Copy `${CLAUDE_PLUGIN_ROOT}/usage_log.py` to `~/.claude/usage_log.py` (a fixed path, so plugin updates do not break the status line).
2. Read `~/.claude/settings.json`. If it already has a `statusLine`, do not replace it: show the user their current one and ask before changing anything.
3. Otherwise add `"statusLine": {"type": "command", "command": "python3 ~/.claude/usage_log.py"}`. On Windows, if `python3` is not on PATH, use `python` instead.
4. Tell the user: readings are appended to `~/.claude/usage_log.csv` each time the status line refreshes, nothing is sent anywhere, and `/week-meter:week-pace` works after a day or so. The meter is only reported for Pro, Max and Ultra subscriptions.

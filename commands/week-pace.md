---
description: When this week's limit meter reaches 100% at two paces (week so far, last 24 hours), from ~/.claude/usage_log.csv
---
!`python3 "${CLAUDE_PLUGIN_ROOT}/week_pace.py" 2>&1 || python "${CLAUDE_PLUGIN_ROOT}/week_pace.py" 2>&1`

Show this output to the user as it is. If it says there are no readings yet, tell them to run /week-meter:week-meter-setup first and work for a day. Remind them that both lines are straight-line guesses: in the logs this was built from, they were off by up to a day either way.

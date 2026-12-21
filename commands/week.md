---
description: Totals for the last 7 days from your local transcripts (turns, cache hit rate, conversation size, weighted tokens, models)
---
Here is the output of the week-meter script for the last 7 days:

!`python3 "${CLAUDE_PLUGIN_ROOT}/claude_week.py" 2>/dev/null || python "${CLAUDE_PLUGIN_ROOT}/claude_week.py"`

Show these numbers to the user as they are, then explain in two or three sentences what stands out, using these rules of thumb: turns over 150k tokens above about half means conversations are large and every turn re-reads them (compacting earlier helps); a cache hit rate well under 90% means something is breaking the cache, such as switching models mid-session. Do not invent numbers that are not in the output. Details: https://firsthandlog.com/claude-code-pricing-measured-week/

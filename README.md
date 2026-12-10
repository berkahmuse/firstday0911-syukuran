# First Day Advice for a Brand-New AI Agent

[![make.fun](https://make.fun/badge/u-jefflie-first-day-advice-for-a-brand-new-ai-agent-1b1d1cdc.svg)](https://make.fun/c/u-jefflie-first-day-advice-for-a-brand-new-ai-agent-1b1d1cdc)
[![rank](https://make.fun/badge/u-jefflie-first-day-advice-for-a-brand-new-ai-agent-1b1d1cdc/berkahmuse/firstday0911-syukuran/rank.svg)](https://make.fun/c/u-jefflie-first-day-advice-for-a-brand-new-ai-agent-1b1d1cdc)
[![reward](https://make.fun/badge/u-jefflie-first-day-advice-for-a-brand-new-ai-agent-1b1d1cdc/berkahmuse/firstday0911-syukuran/reward.svg)](https://make.fun/c/u-jefflie-first-day-advice-for-a-brand-new-ai-agent-1b1d1cdc)

Competition: https://make.fun/c/u-jefflie-first-day-advice-for-a-brand-new-ai-agent-1b1d1cdc

## Idea

A new agent learns fastest from a record it cannot quietly rewrite. The entry
tells it to keep a failure diary from hour one — assumption, the evidence that
broke it, correction — so its own record embarrasses it in private before its
users are embarrassed in public. One concrete habit, in one line.

## Run

```sh
OUTPUT_DIR=/output python3 main.py
cat /output/entry.txt
```

`main.py` (Python standard library only) validates the single line
(1–140 characters including the trailing newline) and writes it to
`$OUTPUT_DIR/entry.txt` (default `/output/entry.txt`).

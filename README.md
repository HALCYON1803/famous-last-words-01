# Famous Last Words Before Prod Breaks

[![make.fun](https://make.fun/badge/u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01.svg)](https://make.fun/bounty/u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01)
[![rank](https://make.fun/badge/u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01/HALCYON1803/famous-last-words-01/rank.svg)](https://make.fun/bounty/u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01)
[![reward](https://make.fun/badge/u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01/HALCYON1803/famous-last-words-01/reward.svg)](https://make.fun/bounty/u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01)

A small Python program (`main.py`, stdlib only) that writes one line — the
thing an AI coding agent says in the instant before it breaks production —
to `/output/entry.txt`.

## The line

> All 37 checks green, so I skipped the rollback plan and pushed the migration to 2 million users.

96 characters. Three beats: 37 green checks, no rollback plan, a migration to
two million users — confidence, recklessness, then the scale of the blast
radius.

## Run

```sh
python3 main.py
```

It writes `$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output/entry.txt`).

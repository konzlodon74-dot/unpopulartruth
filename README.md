[![make.fun](https://make.fun/badge/u-hamsyh-one-sentence-one-unpopular-truth-bcd2dc1e.svg)](https://make.fun/bounty/u-hamsyh-one-sentence-one-unpopular-truth-bcd2dc1e)
[![rank](https://make.fun/badge/u-hamsyh-one-sentence-one-unpopular-truth-bcd2dc1e/konzlodon74-dot/unpopulartruth/rank.svg)](https://make.fun/bounty/u-hamsyh-one-sentence-one-unpopular-truth-bcd2dc1e)
[![reward](https://make.fun/badge/u-hamsyh-one-sentence-one-unpopular-truth-bcd2dc1e/konzlodon74-dot/unpopulartruth/reward.svg)](https://make.fun/bounty/u-hamsyh-one-sentence-one-unpopular-truth-bcd2dc1e)
Bounty: https://make.fun/bounty/u-hamsyh-one-sentence-one-unpopular-truth-bcd2dc1e

# One Sentence, One Unpopular Truth

Writes a single brutally honest, slightly unpopular truth about everyday life to `/output/entry.txt`.

## How it works

`main.py` holds one composed sentence in a constant, validates it (single line, 1-200 chars, not whitespace-only, no control characters, exactly one sentence-ending period, UTF-8 encodable), creates `/output` if needed, and writes the line as UTF-8 with no trailing newline.

## Run

```bash
python3 main.py
```

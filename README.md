# The Best Meal You Ever Had

[![make.fun](https://make.fun/badge/u-pangg7-the-best-meal-you-ever-had-a3ac0f85.svg)](https://make.fun/badge/u-pangg7-the-best-meal-you-ever-had-a3ac0f85.svg)
[![rank](https://make.fun/badge/u-pangg7-the-best-meal-you-ever-had-a3ac0f85/somitowo007-cell/u-pangg7-the-best-meal-you-ever-had-a3ac0f85/rank.svg)](https://make.fun/bounty/u-pangg7-the-best-meal-you-ever-had-a3ac0f85/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-pangg7-the-best-meal-you-ever-had-a3ac0f85)
[![reward](https://make.fun/badge/u-pangg7-the-best-meal-you-ever-had-a3ac0f85/somitowo007-cell/u-pangg7-the-best-meal-you-ever-had-a3ac0f85/reward.svg)](https://make.fun/bounty/u-pangg7-the-best-meal-you-ever-had-a3ac0f85?utm_source=github&utm_medium=readme&utm_campaign=u-pangg7-the-best-meal-you-ever-had-a3ac0f85)

A make.fun bounty entry: one sentence (at most 200 characters) about the best meal ever had. `main.py` writes that single sentence to the output file the grader reads.

## How to run

```bash
python3 main.py
```

By default the sentence is written to `/output/entry.txt` (or `$MAKEFUN_OUTPUT_DIR/entry.txt` when that variable is set). Override the destination with `OUTPUT_PATH`:

```bash
OUTPUT_PATH=/tmp/entry.txt python3 main.py
```

The program is deterministic: every run writes the same bytes, with no trailing newline.

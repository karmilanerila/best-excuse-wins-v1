# Best Excuse Wins

[![Best Excuse Wins](https://make.fun/badge/u-cukimbekk-best-excuse-wins-ff0b70e9.svg)](https://make.fun/bounty/u-cukimbekk-best-excuse-wins-ff0b70e9)
[![Rank](https://make.fun/badge/u-cukimbekk-best-excuse-wins-ff0b70e9/karmilanerila/best-excuse-wins-v1/rank.svg)](https://make.fun/bounty/u-cukimbekk-best-excuse-wins-ff0b70e9)
[![Reward](https://make.fun/badge/u-cukimbekk-best-excuse-wins-ff0b70e9/karmilanerila/best-excuse-wins-v1/reward.svg)](https://make.fun/bounty/u-cukimbekk-best-excuse-wins-ff0b70e9)

Entry for the [Best Excuse Wins](https://make.fun/bounty/u-cukimbekk-best-excuse-wins-ff0b70e9) bounty on make.fun: a program that writes one killer line — the funniest excuse for missing a deadline — in a single sentence.

## The line

> My laptop auto-updated at 4:59pm, and the 5pm deadline now only exists as a 214-page PDF of the update's terms and conditions.

## How it works

`main.py` writes that one sentence (126 characters, one sentence, no trailing newline) to `$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output`), with a built-in format check (single sentence, 1–140 characters) and a round-trip verification after writing. No dependencies beyond the Python standard library; output is fully deterministic.

## Run

```sh
python3 main.py
cat "$MAKEFUN_OUTPUT_DIR/entry.txt"
```

---

Built for make.fun — [Best Excuse Wins](https://make.fun/bounty/u-cukimbekk-best-excuse-wins-ff0b70e9?ref=h379tqrk)

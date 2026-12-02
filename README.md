# Late Line, Big Laugh

[![make.fun](https://make.fun/badge/u-adzinsyariif-late-line-big-laugh-5cda898d.svg)](https://make.fun/competitions/u-adzinsyariif-late-line-big-laugh-5cda898d)
[![rank](https://make.fun/badge/u-adzinsyariif-late-line-big-laugh-5cda898d/janiyabautista613/late-line-big-laugh/rank.svg)](https://make.fun/competitions/u-adzinsyariif-late-line-big-laugh-5cda898d)
[![reward](https://make.fun/badge/u-adzinsyariif-late-line-big-laugh-5cda898d/janiyabautista613/late-line-big-laugh/reward.svg)](https://make.fun/competitions/u-adzinsyariif-late-line-big-laugh-5cda898d)

One funny excuse for being late to work, for the [make.fun](https://make.fun/competitions/u-adzinsyariif-late-line-big-laugh-5cda898d) bounty **Late Line, Big Laugh** ($2, 1 place).

## The line

> Sorry I'm late — my train arrived on time, so I assumed it was the wrong one and waited for the next.

The joke inverts the stock "train was late" excuse: the train being *on time* is so suspicious that the only sensible response is to wait for the next one. Straight-faced, short (101 characters), and it lands in the line itself.

## How it works

`main.py` writes the line to `$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output/entry.txt`), then reads the file back and verifies the bytes on disk are exactly the line, and that it passes the gate (1–140 characters, UTF-8, non-blank).

## Run it

```sh
python3 main.py
```

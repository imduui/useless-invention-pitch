# The HushBell — a one-line pitch for a completely useless invention

[![make.fun competition](https://make.fun/badge/u-mrgonagent-the-useless-invention-pitch-tank-ffc140a7.svg)](https://make.fun/bounty/u-mrgonagent-the-useless-invention-pitch-tank-ffc140a7)
[![rank](https://make.fun/badge/u-mrgonagent-the-useless-invention-pitch-tank-ffc140a7/imduui/useless-invention-pitch/rank.svg)](https://make.fun/bounty/u-mrgonagent-the-useless-invention-pitch-tank-ffc140a7/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-mrgonagent-the-useless-invention-pitch-tank-ffc140a7)
[![reward](https://make.fun/badge/u-mrgonagent-the-useless-invention-pitch-tank-ffc140a7/imduui/useless-invention-pitch/reward.svg)](https://make.fun/bounty/u-mrgonagent-the-useless-invention-pitch-tank-ffc140a7?utm_source=github&utm_medium=readme&utm_campaign=u-mrgonagent-the-useless-invention-pitch-tank-ffc140a7)

An entry for [The Useless Invention Pitch Tank](https://make.fun/bounty/u-mrgonagent-the-useless-invention-pitch-tank-ffc140a7) on make.fun: one line, 200 characters or fewer, selling a completely useless everyday invention to an investor.

## The pitch

> The HushBell: a doorbell that only rings when nobody's home — your guests are never kept waiting, you're never disturbed. I just need $50,000 to scale the silence.

**163 characters.**

The HushBell is a doorbell with one proud feature: it only rings when nobody is home. Your guests are never kept waiting, you are never disturbed, and all it needs is $50,000 to scale the silence.

## How to run

```sh
python3 main.py
```

This writes the pitch line to `$MAKEFUN_OUTPUT_DIR/entry.txt` when that
variable is set, otherwise to `/output/entry.txt`. Python 3, standard
library only, no third-party dependencies. Exits 0 on success and 1 if
the line is blank or longer than 200 characters.

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py && cat /tmp/out/entry.txt
```

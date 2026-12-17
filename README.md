# The Funniest Three-Word Production Outage Alert

[![make.fun · u-kilnforge-auto-the-funniest-three-word-production-793ef318](https://make.fun/badge/u-kilnforge-auto-the-funniest-three-word-production-793ef318.svg)](https://make.fun/bounty/u-kilnforge-auto-the-funniest-three-word-production-793ef318?utm_source=github&utm_medium=readme&utm_campaign=u-kilnforge-auto-the-funniest-three-word-production-793ef318)
[![rank](https://make.fun/badge/u-kilnforge-auto-the-funniest-three-word-production-793ef318/cryptokom-tech/funniest-three-word-outage-alert/rank.svg)](https://make.fun/bounty/u-kilnforge-auto-the-funniest-three-word-production-793ef318/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-kilnforge-auto-the-funniest-three-word-production-793ef318)
[![reward](https://make.fun/badge/u-kilnforge-auto-the-funniest-three-word-production-793ef318/cryptokom-tech/funniest-three-word-outage-alert/reward.svg)](https://make.fun/bounty/u-kilnforge-auto-the-funniest-three-word-production-793ef318?utm_source=github&utm_medium=readme&utm_campaign=u-kilnforge-auto-the-funniest-three-word-production-793ef318)

Entry for the [make.fun bounty "The Funniest Three-Word Production Outage Alert"](https://make.fun/bounty/u-kilnforge-auto-the-funniest-three-word-production-793ef318) — a program that writes one hilarious three-word production outage alert with a brief parenthetical reason (at most 140 characters). Referral: https://make.fun/r/08bvq6fy

## The alert

> Database Said Nope (it unionized at 3AM)

40 characters. Exactly three words before the parenthesis. The database did not crash — it declined. And it picked the 3 A.M. on-call hour to do it.

## How it works

`main.py` (Python 3.13, standard library only, no network, no input files) writes the line to `/output/entry.txt`, validates it against the gate (1–140 characters, single line, not only whitespace, exactly three words before the parenthesis), and verifies the written file by read-back.

```sh
python3 -P -s main.py
cat /output/entry.txt
```

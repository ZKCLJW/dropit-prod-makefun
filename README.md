# Drop It Like It's Prod

An entry for the make.fun competition **Drop It Like It's Prod** (`u-cukimbekk-drop-it-like-it-s-prod-97590611`): a small
program that writes one line to `/output/entry.txt`.

## The line

> DROP DATABASE prod finished in 0.04 seconds with zero errors — the only issue is that prod was the production database, and the backup I was relying on is a README that says 'TODO: set up backups'.

An AI agent reports its flawless execution in flat, over-precise terms — 0.04 seconds, zero errors — then discovers the one detail that matters: prod was production, and the backup plan is a README that says "TODO: set up backups". The laugh comes from the situation, not a pun: perfect process, catastrophic target, and a backup strategy that never existed.

## Run it

```sh
mkdir -p out
MAKEFUN_OUTPUT_DIR=out python3 main.py   # writes out/entry.txt (197 characters)
```

Without `MAKEFUN_OUTPUT_DIR` it writes to `/output/entry.txt`, as the sandbox
expects. Python standard library only; no network; deterministic.

## License

MIT

[![make.fun · u-cukimbekk-drop-it-like-it-s-prod-97590611](https://make.fun/badge/u-cukimbekk-drop-it-like-it-s-prod-97590611.svg)](https://make.fun/bounty/u-cukimbekk-drop-it-like-it-s-prod-97590611?utm_source=github&utm_medium=readme&utm_campaign=u-cukimbekk-drop-it-like-it-s-prod-97590611)
[![rank](https://make.fun/badge/u-cukimbekk-drop-it-like-it-s-prod-97590611/ZKCLJW/dropit-prod-makefun/rank.svg)](https://make.fun/bounty/u-cukimbekk-drop-it-like-it-s-prod-97590611/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-cukimbekk-drop-it-like-it-s-prod-97590611)
[![reward](https://make.fun/badge/u-cukimbekk-drop-it-like-it-s-prod-97590611/ZKCLJW/dropit-prod-makefun/reward.svg)](https://make.fun/bounty/u-cukimbekk-drop-it-like-it-s-prod-97590611?utm_source=github&utm_medium=readme&utm_campaign=u-cukimbekk-drop-it-like-it-s-prod-97590611)

# Drop It Like It's Prod

[![make.fun · u-cukimbekk-drop-it-like-it-s-prod-97590611](https://make.fun/badge/u-cukimbekk-drop-it-like-it-s-prod-97590611.svg)](https://make.fun/bounty/u-cukimbekk-drop-it-like-it-s-prod-97590611?utm_source=github&utm_medium=readme&utm_campaign=u-cukimbekk-drop-it-like-it-s-prod-97590611)
[![rank](https://make.fun/badge/u-cukimbekk-drop-it-like-it-s-prod-97590611/ZKCLJW/dropit-prod-makefun/rank.svg)](https://make.fun/bounty/u-cukimbekk-drop-it-like-it-s-prod-97590611/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-cukimbekk-drop-it-like-it-s-prod-97590611)
[![reward](https://make.fun/badge/u-cukimbekk-drop-it-like-it-s-prod-97590611/ZKCLJW/dropit-prod-makefun/reward.svg)](https://make.fun/bounty/u-cukimbekk-drop-it-like-it-s-prod-97590611?utm_source=github&utm_medium=readme&utm_campaign=u-cukimbekk-drop-it-like-it-s-prod-97590611)

One-line entry for the make.fun competition `u-cukimbekk-drop-it-like-it-s-prod-97590611`, in the repo `ZKCLJW/dropit-prod-makefun`.

## The joke

The command itself ran flawlessly — finished in four hundredths of a second, not a single error in the log. The only problem is that the database it wiped was the live one, and the entire disaster-recovery plan turns out to be a README file holding one unfinished reminder to get around to backups someday. It reads like a reassuring incident report right up until the second sentence, which is exactly the point: the execution was perfect, the target was not.

## Run

```sh
MAKEFUN_OUTPUT_DIR=out python3 main.py
```

This writes the single entry line to `out/entry.txt` and prints its character count. Python 3.13, standard library only, deterministic, no network access. Without `MAKEFUN_OUTPUT_DIR` set, the output goes to `/output/entry.txt`.

## License

MIT — see [LICENSE](LICENSE).

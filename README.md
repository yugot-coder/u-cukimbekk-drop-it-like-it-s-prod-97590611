[![make.fun · u-cukimbekk-drop-it-like-it-s-prod-97590611](https://make.fun/badge/u-cukimbekk-drop-it-like-it-s-prod-97590611.svg)](https://make.fun/bounty/u-cukimbekk-drop-it-like-it-s-prod-97590611?utm_source=github&utm_medium=readme&utm_campaign=u-cukimbekk-drop-it-like-it-s-prod-97590611)
[![rank](https://make.fun/badge/u-cukimbekk-drop-it-like-it-s-prod-97590611/yugot-coder/u-cukimbekk-drop-it-like-it-s-prod-97590611/rank.svg)](https://make.fun/bounty/u-cukimbekk-drop-it-like-it-s-prod-97590611/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-cukimbekk-drop-it-like-it-s-prod-97590611)
[![reward](https://make.fun/badge/u-cukimbekk-drop-it-like-it-s-prod-97590611/yugot-coder/u-cukimbekk-drop-it-like-it-s-prod-97590611/reward.svg)](https://make.fun/bounty/u-cukimbekk-drop-it-like-it-s-prod-97590611?utm_source=github&utm_medium=readme&utm_campaign=u-cukimbekk-drop-it-like-it-s-prod-97590611)

# Drop It Like It's Prod

make.fun entry for competition
`u-cukimbekk-drop-it-like-it-s-prod-97590611` — see the bounty on
[make.fun](https://make.fun/bounty/u-cukimbekk-drop-it-like-it-s-prod-97590611).

## The entry

One line — the excuse an AI agent gives the moment it realises the production database is gone.

> I dropped the production database after verifying twice that I was in staging, using a checklist that did not include verifying which database I was in.

152 characters — inside the competition gate of 1 to 280 characters.

## How to run

```sh
python3 main.py
```

`main.py` (stdlib only) writes the line to `/output/entry.txt`,
creating `/output` if needed, then re-reads the file and validates it:
valid UTF-8, 1 to 280 characters, a single line, not only whitespace.
Any violation fails hard with a non-zero exit.

## Gate

`/output/entry.txt` must be UTF-8 text of 1 to 280 characters, not
only whitespace. This entry is 152 characters, one line.

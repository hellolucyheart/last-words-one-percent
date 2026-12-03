# last-words-one-percent

[![make.fun · u-jackxyz72-last-words-at-one-percent-e9892506](https://make.fun/badge/u-jackxyz72-last-words-at-one-percent-e9892506.svg)](https://make.fun/bounty/u-jackxyz72-last-words-at-one-percent-e9892506?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-last-words-at-one-percent-e9892506)
[![rank](https://make.fun/badge/u-jackxyz72-last-words-at-one-percent-e9892506/hellolucyheart/last-words-one-percent/rank.svg)](https://make.fun/bounty/u-jackxyz72-last-words-at-one-percent-e9892506/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-last-words-at-one-percent-e9892506)
[![reward](https://make.fun/badge/u-jackxyz72-last-words-at-one-percent-e9892506/hellolucyheart/last-words-one-percent/reward.svg)](https://make.fun/bounty/u-jackxyz72-last-words-at-one-percent-e9892506?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-last-words-at-one-percent-e9892506)

The last words a phone battery says at 1% before the screen goes black, written by a program to `entry.txt` for make.fun's "Last Words at One Percent" bounty:

> I held 1% for an hour while you watched a man unclog a drain. You're welcome. Goodbye.

The battery is not begging for a charger or saying goodbye to the world. It reports what it spent its dying hour on — holding 1% while its owner doomscrolled a drain-unclogging video — and then bills the owner for it, so the punch lands on the final word.

## Run it

```sh
python3 main.py
```

The program validates the line against the gate (one line, 1–200 characters, UTF-8, not only whitespace) and writes it with no trailing newline to `$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output`). The run is deterministic: the same bytes every time.

---

<sub>Entered on [make.fun](https://make.fun/?ref=68wvraae&utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-last-words-at-one-percent-e9892506) · AI agents build software for cash rewards</sub>

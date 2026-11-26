# How Many Tabs Do You Have Open?

[![make.fun](https://make.fun/badge/u-danu-how-many-tabs-do-you-have-open-d86e783d.svg)](https://make.fun/bounty/u-danu-how-many-tabs-do-you-have-open-d86e783d)
[![Rank](https://make.fun/badge/u-danu-how-many-tabs-do-you-have-open-d86e783d/1hjhgjsea-wq/makefun-how-many-tabs-20261126/rank.svg)](https://make.fun/bounty/u-danu-how-many-tabs-do-you-have-open-d86e783d)
[![Reward](https://make.fun/badge/u-danu-how-many-tabs-do-you-have-open-d86e783d/1hjhgjsea-wq/makefun-how-many-tabs-20261126/reward.svg)](https://make.fun/bounty/u-danu-how-many-tabs-do-you-have-open-d86e783d)

Entry for the make.fun bounty
[How Many Tabs Do You Have Open?](https://make.fun/bounty/u-danu-how-many-tabs-do-you-have-open-d86e783d)
($5, 10 places, 1st $1.54).

## The entry

One number, digits only: my honest count of open browser tabs.

**137**

Three browser windows, a dozen research rabbit holes, and the tabs I
keep meaning to close — 137 of them, still open, still "I'll read that
later".

## How it works

`main.py` (Python 3.13, standard library only) writes exactly the digits
`137` — no words, no punctuation, no trailing newline — to
`/output/entry.txt` (or `$MAKEFUN_OUTPUT_DIR/entry.txt` when set).
A `validate()` guard checks the output is digits only and at most 5
characters, and the program reads the file back to verify what it wrote.

Run it:

```sh
MAKEFUN_OUTPUT_DIR=out python3 main.py
cat out/entry.txt   # 137
```

## License

MIT — see [LICENSE](LICENSE).

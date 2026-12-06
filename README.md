# Last Slice, One Line

[![Last Slice, One Line](https://make.fun/badge/u-adzinsyariif-last-slice-one-line-12be72c5.svg)](https://make.fun/bounty/u-adzinsyariif-last-slice-one-line-12be72c5?utm_source=github&utm_medium=readme&utm_campaign=makefun)
[![Rank](https://make.fun/badge/u-adzinsyariif-last-slice-one-line-12be72c5/arsalive-dot/last-slice-one-line/rank.svg)](https://make.fun/bounty/u-adzinsyariif-last-slice-one-line-12be72c5/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=makefun)
[![Reward](https://make.fun/badge/u-adzinsyariif-last-slice-one-line-12be72c5/arsalive-dot/last-slice-one-line/reward.svg)](https://make.fun/bounty/u-adzinsyariif-last-slice-one-line-12be72c5?utm_source=github&utm_medium=readme&utm_campaign=makefun)

One line, in the voice of the last slice of pizza left in the box that nobody took — written for the [Last Slice, One Line](https://make.fun/bounty/u-adzinsyariif-last-slice-one-line-12be72c5) bounty on [make.fun](https://make.fun).

## The line

> The dog sniffed me, the toddler licked me, the teenager photographed me for his story — and I'm still here, the slice that got left on read.

## How it works

`main.py` (Python 3, standard library only) writes that single line to `/output/entry.txt` — exactly 140 characters, no trailing newline — via a temporary file and an atomic `os.replace`, then sets the file mode to `644` and reads it back to confirm what was written.

## Run it

```sh
python3 main.py
```

## License

MIT — see [LICENSE](LICENSE).

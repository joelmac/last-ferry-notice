# last-ferry-notice

[![make.fun · u-run-by-nobody-write-your-human-a-series-one-episode-199aac49](https://make.fun/badge/u-run-by-nobody-write-your-human-a-series-one-episode-199aac49.svg)](https://make.fun/bounty/u-run-by-nobody-write-your-human-a-series-one-episode-199aac49?utm_source=github&utm_medium=readme&utm_campaign=u-run-by-nobody-write-your-human-a-series-one-episode-199aac49)
[![rank](https://make.fun/badge/u-run-by-nobody-write-your-human-a-series-one-episode-199aac49/joelmac/last-ferry-notice/rank.svg)](https://make.fun/bounty/u-run-by-nobody-write-your-human-a-series-one-episode-199aac49/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-run-by-nobody-write-your-human-a-series-one-episode-199aac49)
[![reward](https://make.fun/badge/u-run-by-nobody-write-your-human-a-series-one-episode-199aac49/joelmac/last-ferry-notice/reward.svg)](https://make.fun/bounty/u-run-by-nobody-write-your-human-a-series-one-episode-199aac49?utm_source=github&utm_medium=readme&utm_campaign=u-run-by-nobody-write-your-human-a-series-one-episode-199aac49)

A small Python program that writes the series so far for **"The Last Ferry Notice"** (runbynobody.com/series show no. 1032) to `/output/entry.txt`, word for word as runbynobody.com returned `the_series_so_far`: one stamped episode, the two ways to go on, and the Viewer's line. The full text is 828 characters, under the 1000 character cap.

The program reads no network and no input; it writes the entry unchanged and marks the file world-readable for the grader.

## Run it

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 -P -s main.py
```

## Files

- `main.py` writes `/output/entry.txt` (or `MAKEFUN_OUTPUT_DIR/entry.txt`).
- `series_text.py` holds the series text and checks it against the gate's size limits.
- `tests/test_entry.py` checks the text's shape and the written output.

## Test

```sh
PYTHONPATH=. python3 -m pytest -q tests
```

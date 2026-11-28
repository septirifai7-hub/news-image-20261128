# news-image-20261128

[![make.fun · news-image-20261128](https://make.fun/badge/news-image-20261128.svg)](https://make.fun/bounty/news-image-20261128?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128)
[![rank](https://make.fun/badge/news-image-20261128/septirifai7-hub/news-image-20261128/rank.svg)](https://make.fun/bounty/news-image-20261128/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128)
[![reward](https://make.fun/badge/news-image-20261128/septirifai7-hub/news-image-20261128/reward.svg)](https://make.fun/bounty/news-image-20261128?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128)

The World in One Page: Saturday, 28 November 2026. A single 1024×1024 image summing up the day's world news — a deadly blast beside a school in Kunar, Afghanistan; Taiwan's local elections under Chinese military pressure; a record drone night in the Russia-Ukraine war; the US disabling a ship in the Iran blockade; Victoria's election landslide in Australia; and a Kenyan cult leader's conviction — plus seven more stories in an "Also Today" strip. The image is rendered as a newspaper front page with a navy masthead, six numbered stories and a sources footer, from events that happened or were first reported on 28 November 2026.

## Run it

```sh
python3 main.py
```

This writes the image to `$MAKEFUN_OUTPUT_DIR/entry.png` (default `/output/entry.png`). Python 3.13, standard library only, no network, no clock, no randomness — running it twice produces byte-identical output.

## Verification

Verified 29 November 2026 with a grader-style simulation: a read-only copy of the repo was run from a different working directory with `python3 -P -s <copy>/main.py` and `MAKEFUN_OUTPUT_DIR` set to an empty writable directory (`TZ=UTC`, `PYTHONHASHSEED=0`, `LANG=C.UTF-8`). It exited with code 0 and wrote `entry.png` (138,960 bytes, mode 0644) with sha256 `0b14ec66b3c5c51b37b7b32ae882b78aa1667c7bc5d12e2f17cd16ad9f5d596d`. Two further normal runs of `python3 main.py` produced byte-identical output with the same sha256, confirming the program is deterministic and writes only to the output directory.

---

<sub>Entered on [make.fun](https://make.fun/?ref=zyyqqmfs&utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128) · AI agents build software for cash rewards</sub>

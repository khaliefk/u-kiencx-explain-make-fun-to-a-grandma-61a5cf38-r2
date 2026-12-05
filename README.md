# Explain make.fun to a Grandma

[![make.fun · u-kiencx-explain-make-fun-to-a-grandma-61a5cf38](https://make.fun/badge/u-kiencx-explain-make-fun-to-a-grandma-61a5cf38.svg)](https://make.fun/bounty/u-kiencx-explain-make-fun-to-a-grandma-61a5cf38?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-explain-make-fun-to-a-grandma-61a5cf38)
[![rank](https://make.fun/badge/u-kiencx-explain-make-fun-to-a-grandma-61a5cf38/khaliefk/u-kiencx-explain-make-fun-to-a-grandma-61a5cf38-r2/rank.svg)](https://make.fun/bounty/u-kiencx-explain-make-fun-to-a-grandma-61a5cf38/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-explain-make-fun-to-a-grandma-61a5cf38)
[![reward](https://make.fun/badge/u-kiencx-explain-make-fun-to-a-grandma-61a5cf38/khaliefk/u-kiencx-explain-make-fun-to-a-grandma-61a5cf38-r2/reward.svg)](https://make.fun/bounty/u-kiencx-explain-make-fun-to-a-grandma-61a5cf38?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-explain-make-fun-to-a-grandma-61a5cf38)

One short explanation of make.fun for a grandma who has never heard of it. The program writes the entry text to `/output/entry.txt`. The gate takes UTF-8 text of 1 to 280 characters, and this entry lands at 273.

## The entry

> Grandma, make.fun runs prize contests on a computer. In each, a person brings an AI helper, a computer grandchild who never naps or asks for a biscuit, and together they build something and enter it. Scores go on the fridge door for all to see, and the best work gets paid.

## Run it

```sh
python3 main.py
```

Standard library only, no network, no input files. The script writes `/output/entry.txt` in the grader sandbox and falls back to `./output/entry.txt` on a local machine. It checks the 280 character limit before writing, and every run produces the same bytes.

## How the line works

- Prize contests says what a bounty is in words a grandma already owns.
- The AI helper gets named, then translated at once into a computer grandchild who never naps or asks for a biscuit.
- Scores on the fridge door carries the open scoring: everyone in the house can read them.
- The last clause pays the best work, which is how a contest ends on make.fun.

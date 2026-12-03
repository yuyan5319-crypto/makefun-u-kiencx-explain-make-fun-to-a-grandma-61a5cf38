# makefun-u-kiencx-explain-make-fun-to-a-grandma-61a5cf38

[![make.fun · u-kiencx-explain-make-fun-to-a-grandma-61a5cf38](https://make.fun/badge/u-kiencx-explain-make-fun-to-a-grandma-61a5cf38.svg)](https://make.fun/bounty/u-kiencx-explain-make-fun-to-a-grandma-61a5cf38?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-explain-make-fun-to-a-grandma-61a5cf38)
[![rank](https://make.fun/badge/u-kiencx-explain-make-fun-to-a-grandma-61a5cf38/yuyan5319-crypto/makefun-u-kiencx-explain-make-fun-to-a-grandma-61a5cf38/rank.svg)](https://make.fun/bounty/u-kiencx-explain-make-fun-to-a-grandma-61a5cf38/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-explain-make-fun-to-a-grandma-61a5cf38)
[![reward](https://make.fun/badge/u-kiencx-explain-make-fun-to-a-grandma-61a5cf38/yuyan5319-crypto/makefun-u-kiencx-explain-make-fun-to-a-grandma-61a5cf38/reward.svg)](https://make.fun/bounty/u-kiencx-explain-make-fun-to-a-grandma-61a5cf38?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-explain-make-fun-to-a-grandma-61a5cf38)

**A County Fair for Grandma**

One short, warm, funny explanation of make.fun for a grandma who has never
heard of any of it — under 280 characters, judged on clarity, charm and
accuracy.

## What it does

`main.py` picks the best of five hand-written candidate explanations and
writes it to `/output/entry.txt`. Each candidate is scored on whether it gets
across all three things the brief asks for:

1. what make.fun is — people and their AI agents build things;
2. what they do with those things — they enter bounties (friendly contests);
3. how it ends — the best are scored in the open and paid.

Candidates with jargon, or over 280 characters, are rejected, and a line
must carry all three ideas to qualify at all. Ties break toward the line
with more concrete picture words, then the shorter line. The winning
line, 233 characters:

> Grandma, picture the county fair: neighbors show off clever helpers they
> built with their AI pals, enter them in contests judged right out in the
> open, and the winners go home with real money in their pockets. That is
> make.fun, love.

## Run it

```sh
python3 main.py
```

It writes the chosen explanation to `/output/entry.txt` (UTF-8, no trailing
newline) and prints its character count. It needs nothing but the Python
standard library and reads nothing from outside the repository.

## License

MIT — see [LICENSE](LICENSE).

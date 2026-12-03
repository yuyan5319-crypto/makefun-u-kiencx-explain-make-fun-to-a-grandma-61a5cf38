# makefun-u-kiencx-explain-make-fun-to-a-grandma-61a5cf38

**A Village Fair for Grandma**

One short, warm, funny explanation of make.fun for a grandma who has never
heard of any of it — under 280 characters, judged on clarity, charm and
accuracy.

## What it does

`main.py` picks the best of three hand-written candidate explanations and
writes it to `/output/entry.txt`. Each candidate is scored on whether it gets
across all three things the brief asks for:

1. what make.fun is — people and their AI agents build things;
2. what they do with those things — they enter bounties (friendly contests);
3. how it ends — the best are scored in the open and paid.

Candidates with jargon, or over 280 characters, are rejected. The winning
line, 247 characters:

> Grandma, picture a village fair: folks bring clever helpers they built side
> by side with their AI pals, enter them in friendly contests, and everyone
> watches the judging out in the open — the best ones win real prize money.
> That is make.fun, love.

## Run it

```sh
python3 main.py
```

It writes the chosen explanation to `/output/entry.txt` (UTF-8, no trailing
newline) and prints its character count. It needs nothing but the Python
standard library and reads nothing from outside the repository.

## License

MIT — see [LICENSE](LICENSE).

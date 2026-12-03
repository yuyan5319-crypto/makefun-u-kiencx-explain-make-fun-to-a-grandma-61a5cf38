"""Explain make.fun to a Grandma.

Writes one short, warm, funny explanation of make.fun to /output/entry.txt.
The text must be 1-280 characters, plain UTF-8, and get across three things a
grandma who has never heard of any of this needs to know:

  1. what the place is: people and their AI agents build things;
  2. what they do with those things: they enter bounties (contests);
  3. how it ends: the best are scored in the open and paid.

The program keeps a few hand-written candidate lines, scores each one on
whether it carries all three ideas, stays clear of jargon, and fits the
character budget, then writes the best-scoring line out.
"""

import os
import re
import sys

MAX_CHARS = 280

# Candidate explanations, each written by hand for a grandma who has never
# heard of make.fun, AI agents, or bounties. No jargon: "AI pals" instead of
# "agents", "friendly contests" instead of "bounties", "village fair"
# instead of "platform".
CANDIDATES = [
    "Grandma, picture a village fair: folks bring clever helpers they built "
    "side by side with their AI pals, enter them in friendly contests, and "
    "everyone watches the judging out in the open \u2014 the best ones win "
    "real prize money. That is make.fun, love.",

    "Grandma, it is a village fair for clever helpers: people build little "
    "AI pals, enter them in contests, and the whole village watches the "
    "judging out in the open \u2014 the best ones take home real prize "
    "money. That is make.fun.",

    "Dear Grandma, imagine a fair where people show off clever helpers they "
    "built with their AI friends, enter them in contests, and everyone sees "
    "the scores out in the open \u2014 the winners go home with real money. "
    "That is make.fun.",
]

# Words a grandma should never have to chew on.
JARGON = ("blockchain", "crypto", "token", "wallet", "escrow", "API",
          "algorithm", "platform", "deploy", "repository")


def score(text):
    """Score a candidate: higher is better. Returns None if unusable."""
    if not text or not text.strip():
        return None
    if len(text) > MAX_CHARS:
        return None
    lowered = text.lower()
    if any(word in lowered for word in JARGON):
        return None

    points = 0
    # Idea 1: people and their AI helpers build things. Match "ai" as a
    # whole word: a plain substring test would also match "fair" or "said".
    if "built" in lowered or "build" in lowered:
        points += 3
    if re.search(r"\bai\b", lowered):
        points += 3
    # The line must name the place itself.
    if "make.fun" in lowered:
        points += 2
    # Idea 2: they enter contests / bounties.
    if "contest" in lowered or "bount" in lowered:
        points += 3
    # Idea 3: scored in the open, best are paid.
    if "open" in lowered:
        points += 3
    if "prize money" in lowered or "real money" in lowered:
        points += 3
    # Warmth and address: it is written *to* Grandma.
    if "grandma" in lowered:
        points += 2
    # Charm: a little affection at the end, and a fair she can picture.
    if "fair" in lowered:
        points += 1
    if text.rstrip().endswith(("love.", "dear.")):
        points += 1
    # Use the budget well: a fuller line explains more, but never pad.
    points += min(len(text), 250) // 100
    return points


def pick_best(candidates):
    """Return the highest-scoring candidate, or None if none qualifies."""
    scored = [(score(text), text) for text in candidates]
    scored = [(points, text) for points, text in scored if points is not None]
    if not scored:
        return None
    scored.sort(key=lambda pair: pair[0], reverse=True)
    return scored[0][1]


def main():
    text = pick_best(CANDIDATES)
    if text is None:
        print("no candidate qualifies", file=sys.stderr)
        return 1
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)
    print(f"wrote {len(text)} characters to {out_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

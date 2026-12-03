"""Explain make.fun to a Grandma.

Writes one short, warm, funny explanation of make.fun to /output/entry.txt.
The text must be 1-280 characters, plain UTF-8, and get across three things a
grandma who has never heard of any of this needs to know:

  1. what the place is: people and their AI agents build things;
  2. what they do with those things: they enter bounties (contests);
  3. how it ends: the best are scored in the open and paid.

The program keeps a few hand-written candidate lines, each built around one
picture a grandma already knows (bingo night, the church fair, the county
fair), and only accepts a line that carries all three ideas, stays clear of
jargon, and fits the character budget. It then writes the best-scoring line
out, so the entry is picked by the rules, not by gut feel.
"""

import os
import re
import sys

MAX_CHARS = 280

# Candidate explanations, each written by hand for a grandma who has never
# heard of make.fun, AI agents, or bounties. No jargon: "AI pals" instead of
# "agents", "friendly contests" instead of "bounties", a fair or a bingo
# night instead of "platform". Every line names the place, addresses her
# directly, and ends with the payoff: real money for the best.
CANDIDATES = [
    "Grandma, think of bingo night: folks build clever little helpers with "
    "their AI pals, enter them in friendly contests, and the whole room "
    "watches the scores called out in the open \u2014 the best ones take "
    "home real prize money. That is make.fun, love.",

    "Dear Grandma, it is a church-fair baking contest for clever helpers: "
    "people build them with their AI friends, enter them to be judged out "
    "in the open, and the winners go home with real money. That is "
    "make.fun.",

    "Grandma, picture the county fair: neighbors show off clever helpers "
    "they built with their AI pals, enter them in contests judged right out "
    "in the open, and the winners go home with real money in their pockets. "
    "That is make.fun, love.",

    "Grandma, it is a village fair for clever helpers: people build them "
    "with their AI pals, enter them in friendly contests, and everyone "
    "watches the judging out in the open \u2014 the best helpers win real "
    "prize money. That is make.fun, love.",

    "Grandma, it is your bridge club, but for clever helpers: folks build "
    "them with their AI pals, enter them in friendly contests, and everyone "
    "watches the scores out in the open \u2014 the best take home real "
    "prize money. That is make.fun, love.",
]

# Words a grandma should never have to chew on.
JARGON = ("blockchain", "crypto", "token", "wallet", "escrow", "api",
          "algorithm", "platform", "deploy", "repository", "usdc",
          "solana")


def _has_build(lowered):
    """Idea 1: people and their AI helpers build things."""
    built = "built" in lowered or "build" in lowered
    ai = re.search(r"\bai\b", lowered) is not None
    return built and ai


def _has_contest(lowered):
    """Idea 2: they enter bounties / contests with those things."""
    return "contest" in lowered or "bount" in lowered


def _has_open_scoring(lowered):
    """Idea 3: the best are scored in the open and paid."""
    open_scored = "open" in lowered
    paid = ("prize money" in lowered or "real money" in lowered
            or "paid" in lowered)
    return open_scored and paid


def score(text):
    """Score a candidate: higher is better. Returns None if unusable.

    A line is unusable unless it carries all three ideas, names the place,
    fits the budget, and has no jargon. The score then rewards clarity
    (short words, one picture), warmth (addressed to her, an affectionate
    close), and using the budget well without padding.
    """
    if not text or not text.strip():
        return None
    if len(text) > MAX_CHARS:
        return None
    lowered = text.lower()
    if any(word in lowered for word in JARGON):
        return None
    if not _has_build(lowered):
        return None
    if not _has_contest(lowered):
        return None
    if not _has_open_scoring(lowered):
        return None
    if "make.fun" not in lowered:
        return None
    if "grandma" not in lowered:
        return None

    points = 0
    # Each idea carried earns its share; the open scoring is the hardest
    # to land in one breath, so it earns the most.
    points += 3  # build with AI helpers
    points += 3  # contests / bounties
    points += 4  # scored in the open, best paid
    points += 2  # names make.fun
    points += 2  # addressed to Grandma
    # Charm: one picture she can see (fair, bingo night, baking contest),
    # and an affectionate close.
    if "fair" in lowered or "bingo" in lowered:
        points += 1
    if text.rstrip().endswith(("love.", "dear.")):
        points += 1
    # A direct "that is make.fun" landing beats throat clearing.
    if re.search(r"that is make\.fun[.,]", lowered):
        points += 1
    # Use the budget well: a fuller line explains more, but never pad.
    points += min(len(text), 250) // 100
    return points


# Concrete nouns a grandma can picture. When two lines tie on points, the
# one with more of these wins: a picture she can see beats a prettier
# sentence she cannot.
PICTURE_WORDS = ("bingo", "fair", "room", "neighbors", "pockets", "baking",
                 "church", "county", "village", "bridge", "club", "helpers")


def picture_hits(text):
    """Count the distinct picture words a candidate line carries."""
    lowered = text.lower()
    return sum(1 for word in PICTURE_WORDS if word in lowered)


def pick_best(candidates):
    """Return the highest-scoring candidate, or None if none qualifies.

    Ties break toward the line with more picture words, then toward the
    shorter line: the clearest picture in the fewest characters wins.
    """
    scored = [(score(text), text) for text in candidates]
    scored = [(points, text) for points, text in scored if points is not None]
    if not scored:
        return None
    scored.sort(key=lambda pair: (pair[0], picture_hits(pair[1]),
                                  -len(pair[1])), reverse=True)
    return scored[0]


def main(argv=None):
    argv = list(sys.argv[1:] if argv is None else argv)
    best = pick_best(CANDIDATES)
    if best is None:
        print("no candidate qualifies", file=sys.stderr)
        return 1
    points, text = best
    if "--list" in argv:
        for candidate in CANDIDATES:
            print(f"{score(candidate)} pic={picture_hits(candidate)}  "
                  f"{len(candidate)}  {candidate}")
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)
    print(f"wrote {len(text)} characters (score {points}) to {out_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

"""Pick the grandma line that lands, then save it.

make.fun, in one breath, for someone who has never heard of any of it:
neighbours build clever helpers together with their AI pals, put them into
friendly contests, and the whole room watches the scores called out in the
open while the best take home real money.

This script holds five hand-written drafts, throws out any draft that drops
one of those three beats, dodges jargon, or runs past 280 characters, and
saves the strongest survivor to /output/entry.txt. Nothing here is fetched
from anywhere else; the drafts live in this file.
"""

import re
import sys
from pathlib import Path

LIMIT = 280
DEST = Path("/output/entry.txt")

# Terms that would make a grandma put the kettle on and give up.
TABOO = {
    "blockchain", "crypto", "token", "wallet", "escrow", "api",
    "algorithm", "platform", "deploy", "repository", "usdc", "solana",
}

# Short labels, so the ranking can say which draft won and why.
DRAFTS = {
    "bingo-night": (
        "Grandma, think of bingo night: folks build clever little helpers "
        "with their AI pals, enter them in friendly contests, and the whole "
        "room watches the scores called out in the open \u2014 the best "
        "ones take home real prize money. That is make.fun, love."
    ),
    "baking-contest": (
        "Dear Grandma, it is a church-fair baking contest for clever "
        "helpers: people build them with their AI friends, enter them to "
        "be judged out in the open, and the winners go home with real "
        "money. That is make.fun."
    ),
    "county-fair": (
        "Grandma, picture the county fair: neighbors show off clever "
        "helpers they built with their AI pals, enter them in contests "
        "judged right out in the open, and the winners go home with real "
        "money in their pockets. That is make.fun, love."
    ),
    "village-fair": (
        "Grandma, it is a village fair for clever helpers: people build "
        "them with their AI pals, enter them in friendly contests, and "
        "everyone watches the judging out in the open \u2014 the best "
        "helpers win real prize money. That is make.fun, love."
    ),
    "bridge-club": (
        "Grandma, it is your bridge club, but for clever helpers: folks "
        "build them with their AI pals, enter them in friendly contests, "
        "and everyone watches the scores out in the open \u2014 the best "
        "take home real prize money. That is make.fun, love."
    ),
}

# Words that paint a scene she already knows. The draft that paints the
# clearest scene wins a tie.
SCENE_WORDS = (
    "bingo", "fair", "room", "neighbors", "pockets", "baking", "church",
    "county", "village", "bridge", "club", "helpers",
)


def _mentions_building(words):
    """Neighbours build things, together with their AI pals."""
    return ("build" in words or "built" in words) and bool(
        re.search(r"\bai\b", words)
    )


def _mentions_contests(words):
    """Those things get entered into contests."""
    return "contest" in words or "bount" in words


def _mentions_open_payday(words):
    """The best are scored where everyone can see, and paid."""
    scored_open = "open" in words
    paid = "prize money" in words or "real money" in words
    return scored_open and paid


def _grade(draft):
    """Grade one draft, or None when it fails a hard rule.

    A draft must name the place, speak to Grandma, carry all three beats,
    stay jargon-free, and fit the budget. Survivors earn marks for each
    beat, for landing on "that is make.fun", and for an affectionate close.
    """
    text = draft.strip()
    if not text or len(text) > LIMIT:
        return None
    words = text.lower()
    if TABOO & set(re.findall(r"[a-z]+", words)):
        return None
    if "make.fun" not in words or "grandma" not in words:
        return None
    if not _mentions_building(words):
        return None
    if not _mentions_contests(words):
        return None
    if not _mentions_open_payday(words):
        return None

    marks = 3 + 3 + 4 + 2 + 2  # build, contest, open payday, name, address
    if "fair" in words or "bingo" in words:
        marks += 1
    if text.endswith(("love.", "dear.")):
        marks += 1
    if re.search(r"that is make\.fun[.,]", words):
        marks += 1
    marks += min(len(text), 250) // 100
    return marks


def _scene_count(draft):
    """How many scene-painting words this draft carries."""
    words = draft.lower()
    return sum(1 for word in SCENE_WORDS if word in words)


def _choose(drafts):
    """Return (label, marks, text) for the winning draft, or None.

    Highest marks first; ties go to the draft with the clearest scene,
    then to the shorter draft. Two drafts sharing the same text is a
    mistake in this file, so it fails loudly instead of ranking quietly.
    """
    seen = {}
    for label, draft in drafts.items():
        if draft in seen:
            print(
                f"drafts {seen[draft]!r} and {label!r} are identical",
                file=sys.stderr,
            )
            return None
        seen[draft] = label
    ranked = []
    for label, draft in drafts.items():
        marks = _grade(draft)
        if marks is not None:
            ranked.append((marks, _scene_count(draft), -len(draft), label, draft))
    if not ranked:
        return None
    ranked.sort(key=lambda row: row[:4], reverse=True)
    marks, _, _, label, draft = ranked[0]
    return label, marks, draft


def main(argv=None):
    args = list(sys.argv[1:] if argv is None else argv)
    if "--show" in args:
        for label, draft in DRAFTS.items():
            print(
                f"{_grade(draft)} scene={_scene_count(draft)} "
                f"len={len(draft)} [{label}] {draft}"
            )
    winner = _choose(DRAFTS)
    if winner is None:
        print("no draft passes the hard rules", file=sys.stderr)
        return 1
    label, marks, text = winner
    DEST.parent.mkdir(parents=True, exist_ok=True)
    DEST.write_text(text, encoding="utf-8", newline="")
    # Round-trip: read the file back and confirm it is exactly the winning
    # draft, 1-280 characters, the way the gate will see it.
    saved = DEST.read_text(encoding="utf-8")
    if saved != text or not 1 <= len(saved) <= LIMIT:
        print("written file does not match the winning draft", file=sys.stderr)
        return 1
    print(f"[{label}] {len(text)} chars, {marks} marks -> {DEST}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

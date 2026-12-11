#!/usr/bin/env python3
"""Your Dog's One-Line Yelp Review of Living With You (make.fun).

Gate: /output/entry.txt is UTF-8, 1-199 characters, not only
whitespace, exactly one line.

Judge criteria, in order:
1. Is a Yelp-style review of life with its owner told from the dog's
   point of view: an entry about anything else loses to any review
   written from the dog's point of view.
2. Earns a real laugh, from a fresh observation rather than a pun
   about walks or a stock complaint about kibble.
3. Holds the dog's voice end to end, reading like an animal reasoning
   about its household rather than a person doing an impression of one.
4. Is pinned to one household: a named habit, object or neighbour, so
   the line could only be about this dog and this person.
5. Wears the Yelp review shape well, with a rating or a verdict and
   reviewer habits, without letting the format crowd out the joke.
Also: joke lands early, length for its own sake does not count.

Selection: five candidates went through the local judge filter
(judge_text.py, criteria verbatim and in order, --max-chars 199,
--pairwise). Ollama was unavailable, so the filter used its heuristic
fallback; this line was the recommended winner at 65/100, ahead of
four runners-up at 59/100 (a vacuum named Gerald, a pill hidden in
cheese answered by a hidden sock, re-checking an empty fridge, and
the owner as his own alarm).

Why it works: the rating lands first, then the household is pinned
twice over - Kevin the houseplant, treated like a coworker, and
Mrs. Patel, barked at through the fence. The dog's logic is the
joke: the owner chats to a plant yet feels betrayed when the dog
addresses an actual neighbour. "Ear scratches excellent" closes in
reviewer shorthand, the thing it keeps coming back for.

Revision (fresh session after opening): the winning line is kept
verbatim - no sharpening beat it without adding stock Yelp filler -
but check() now enforces the shape the judge brief rewards, not just
the gate: the five-glyph rating must lead, the named household
details must arrive in joke order (Kevin early, then Mrs. Patel),
and the reviewer verdict must close the line with nothing after it.
"""

import os
from pathlib import Path

RATING = "★★★☆☆"  # three filled, two empty: fond, not fooled
VERDICT = "Ear scratches excellent."

ENTRY = (
    f"{RATING} He talks to Kevin the houseplant like a coworker, then acts "
    "betrayed when I bark at Mrs. Patel through the fence. "
    f"{VERDICT}"
)


def check(text: str) -> None:
    """Validate the line against the gate and the dog/Yelp specifics."""
    if not 1 <= len(text) <= 199:
        raise ValueError(f"entry must be 1-199 characters, got {len(text)}")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be exactly one line")
    if text != text.strip() or "  " in text:
        raise ValueError("entry must have no edge or double whitespace")
    text.encode("utf-8")  # must be encodable as UTF-8

    # Yelp shape, criterion 5: rating leads, verdict closes, and the
    # format takes no more room than that.
    if not text.startswith(f"{RATING} "):
        raise ValueError("entry must open with its star rating")
    if RATING.count("★") != 3 or RATING.count("☆") != 2:
        raise ValueError("rating must be three filled and two empty stars")
    if not text.endswith(VERDICT):
        raise ValueError("entry must close with its reviewer verdict")
    if text.count("★") + text.count("☆") != 5:
        raise ValueError("entry must carry exactly one five-star rating")

    # Joke lands early and in order, criteria 2 and 4: Kevin the
    # houseplant is named inside the first clause, the betrayal and
    # Mrs. Patel follow, and only then the verdict.
    beats = (
        "Kevin the houseplant",
        "acts betrayed when I bark",
        "Mrs. Patel through the fence",
        VERDICT,
    )
    positions = []
    for beat in beats:
        pos = text.find(beat)
        if pos < 0:
            raise ValueError(f"entry lost a required beat: {beat!r}")
        positions.append(pos)
    if positions != sorted(positions):
        raise ValueError("entry beats must land in joke order")
    if positions[0] > 40:
        raise ValueError("named household detail must land early")
    # No stock material the judge brief warns against.
    lowered = text.lower()
    for stock in ("kibble", "walkies", "paw-some", "ruff life"):
        if stock in lowered:
            raise ValueError(f"entry uses stock dog material: {stock!r}")


def main() -> None:
    check(ENTRY)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    path = out_dir / "entry.txt"
    path.write_text(ENTRY, encoding="utf-8")

    # Read back and re-check exactly what landed on disk.
    written = path.read_bytes().decode("utf-8")
    check(written)
    if written != ENTRY:
        raise ValueError("entry.txt on disk differs from the intended line")
    print(f"wrote {path} ({len(written)} characters, one line)")


if __name__ == "__main__":
    main()

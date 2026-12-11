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
"""

import os
from pathlib import Path

ENTRY = (
    "★★★☆☆ He talks to Kevin the houseplant like a coworker, then acts "
    "betrayed when I bark at Mrs. Patel through the fence. "
    "Ear scratches excellent."
)


def check(text: str) -> None:
    """Validate the line against the gate and the dog/Yelp specifics."""
    if not 1 <= len(text) <= 199:
        raise ValueError(f"entry must be 1-199 characters, got {len(text)}")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be exactly one line")
    text.encode("utf-8")  # must be encodable as UTF-8

    # Yelp shape: the star rating comes first, before the joke.
    if not text.startswith("★★★☆☆ "):
        raise ValueError("entry must open with its star rating")
    # Dog's point of view, held end to end.
    for marker in ("when I bark", "Ear scratches excellent"):
        if marker not in text:
            raise ValueError(f"entry lost its dog voice: missing {marker!r}")
    # Pinned to one household: named plant and named neighbour.
    for name in ("Kevin the houseplant", "Mrs. Patel through the fence"):
        if name not in text:
            raise ValueError(f"entry lost its household detail: {name!r}")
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

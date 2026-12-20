"""The funniest text your dog would send you.

Candidates considered:
1. A dog demanding treats in all caps, easy and expected.
2. A dog reporting a squirrel sighting, charming but familiar.
3. A dog claiming it barked the vacuum into submission, then
   annexing a left shoe as emotional support.

Judge reasoning: the third text has a heroic false victory and a
second smaller crime. The deadpan do not negotiate ending sounds
exactly like a dog who has already decided.
"""

import os
from pathlib import Path


LINE = (
    "mom come home. the vacuum moved by itself. i barked it into "
    "submission. also your left shoe is now my emotional support "
    "shoe. do not negotiate"
)


def build_entry() -> str:
    """Return the final single line entry."""
    text = LINE.strip()
    assert text
    assert "\n" not in text
    assert len(text) <= 160
    assert "do not negotiate" in text
    return text


def output_dir() -> Path:
    """Resolve where the entry file should be written."""
    raw = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    path = Path(raw)
    path.mkdir(parents=True, exist_ok=True)
    return path


def main() -> None:
    entry = build_entry()
    target = output_dir() / "entry.txt"
    target.write_text(entry + "\n", encoding="utf-8")
    print(entry)


if __name__ == "__main__":
    main()

"""Candidates considered:
1. "come home. the mailman looked at the house again. i handled it. also i need a snack for my bravery."
2. "mom come home. the vacuum moved by itself. i barked it into submission. also your left shoe is now my emotional support shoe. do not negotiate"
3. "emergency. my bowl is empty in a way that feels personal. i have checked twice. this is not a drill."

Judge reasoning: Candidate 2 wins because it stacks a specific dog fear, the vacuum, with a proud victory claim, then twists into shoe theft framed as emotional support. The short texting rhythm feels like a real dog sending urgent updates, and the final do not negotiate lands as a confident punchline. Candidate 1 is solid but familiar, candidate 3 is cute but narrower. Self score 90, not a judge score.
"""
import os

LINE = "mom come home. the vacuum moved by itself. i barked it into submission. also your left shoe is now my emotional support shoe. do not negotiate"


def build_entry() -> str:
    assert LINE.strip()
    assert "\n" not in LINE
    assert len(LINE) <= 160, len(LINE)
    return LINE


def output_dir() -> str:
    return os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def main() -> None:
    entry = build_entry()
    out = output_dir()
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(entry + "\n")
    print(entry)


if __name__ == "__main__":
    main()

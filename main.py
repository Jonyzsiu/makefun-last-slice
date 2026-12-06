"""Last Slice, One Line — the last slice of pizza speaks.

The line is assembled from two beats (the crime, then the midnight
return with its see-through excuse) so the setup and the punch land in
a single breath, then written to /output/entry.txt for the judge.
"""

from pathlib import Path

OUT = Path("/output/entry.txt")

# Beat 1: what happened to the rest of the box.
SETUP = "You ate my whole family, closed the lid like a witness"
# Beat 2: the midnight return, and the excuse that gives it away —
# the punch lands here, at the end of the line.
SCENE = "and now you're back at 2 a.m. pretending you only wanted water"


def build_line() -> str:
    line = f"{SETUP}, {SCENE}."
    return line


def main() -> None:
    line = build_line()
    if not (1 <= len(line) <= 140):
        raise SystemExit(f"line is {len(line)} chars, must be 1-140")
    if not line.strip():
        raise SystemExit("line is blank")
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(line, encoding="utf-8")
    print(line)


if __name__ == "__main__":
    main()

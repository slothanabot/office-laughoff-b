#!/usr/bin/env python3
"""make.fun entry: One-Line Office Joke Laugh-Off (office-laughoff-B).

One original one-line joke about office life. The coffee machine's
"Out of Order" sign has outlasted three managers: the sign is the
most permanent fixture in the office -- leadership changes, the
broken coffee machine stays. The humour is in the sign's seniority,
which is exactly how office infrastructure feels.

The script validates the line against the competition gate
(RULES.txt: /output/entry.txt must hold UTF-8 text of 1 to 200
characters, not only whitespace, a single line) and writes it out.
"""

from pathlib import Path

OUT = Path("/output/entry.txt")
LIMIT = 200


def build_line():
    """Return the office joke.

    The punch is the sign outranking the managers: it has survived
    more leadership changes than any actual employee.
    """
    return (
        "The office coffee machine has a sign saying Out of Order "
        "that has been there longer than three of our managers."
    )


def validate(line):
    """Check the entry against the sealed gate; exit if it fails."""
    problems = []
    if not line or not line.strip():
        problems.append("empty")
    if line != line.strip():
        problems.append("leading/trailing whitespace")
    if len(line) > LIMIT:
        problems.append("too long: %d chars" % len(line))
    if "\n" in line.strip():
        problems.append("not a single line")
    if problems:
        raise SystemExit("gate failed: " + "; ".join(problems))


def run():
    line = build_line()
    validate(line)
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(line, encoding="utf-8")
    saved = OUT.read_text(encoding="utf-8")
    assert saved == line, "round-trip mismatch"
    print("Wrote %s (%d chars, %d chars of headroom)"
          % (OUT, len(saved), LIMIT - len(saved)))
    print(saved)


if __name__ == "__main__":
    run()

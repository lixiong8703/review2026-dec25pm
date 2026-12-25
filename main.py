"""One-line review of my own life in 2026, at most 200 characters.

Writes the champion line from line.py to /output/entry.txt after
checking the gate rules: 1-200 characters, single line, single
sentence, on subject (a critic-style review of the writer's own
year), with the punchline landing at the very end.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from line import LINE

MAX_CHARS = 200  # gate limit from kit/RULES.txt


def check(line: str) -> None:
    assert 1 <= len(line) <= MAX_CHARS, len(line)
    assert "\n" not in line and line.strip() == line
    assert "  " not in line, line
    # One sentence only: a single full stop, at the end.
    assert line.count(".") == 1 and line.endswith("."), line
    # Punchline must land at the very end, per the judge brief.
    assert line.endswith("better planner."), line
    for required in ("remake of last year", "four highlighters", "ghosted February"):
        assert required in line, required


def main() -> None:
    check(LINE)
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE, encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()

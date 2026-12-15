"""One line a fridge would text its owner at 3 a.m."""

from pathlib import Path

LIMIT = 160
LINE = (
    "It's 3 a.m. The leftover cake and I have talked, and we both "
    "think you should come downstairs."
)


def main() -> None:
    assert 1 <= len(LINE) <= LIMIT and "\n" not in LINE
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()

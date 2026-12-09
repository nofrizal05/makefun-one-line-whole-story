"""One Line, One Whole Story — a complete tiny story in a single line."""

from pathlib import Path

# Draft: a widow, two cups, and a sunrise she finally faces.
# Revision: traded mood for plot — a kindness, a season passing, and a
# final note that reframes who the old woman was all along.
STORY = (
    "All winter the night porter let the old woman sleep free in Room 9, "
    "never asking her name; in spring she left him the hotel and a note: "
    "'You were the only one who treated its owner like a guest.'"
)


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(STORY, encoding="utf-8")


if __name__ == "__main__":
    main()

"""One Line, One Whole Story — a complete tiny story in a single line.

Story beats, in order:
1. Setup / kindness: all winter, a night porter lets an old woman
   sleep free in Room 9 and never asks her name.
2. Turn: in spring she leaves — not empty-handed, but leaving him
   the hotel itself.
3. Reveal / payoff: her note reframes the whole winter — she was
   the owner all along, and he was the only one who treated her
   like a guest rather than a burden or a boss.

The line is kept to a single sentence so the kindness, the passing
season, and the reveal land as one continuous arc.
"""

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

"""Smart fridge, fourth 2 AM opening: one message for the family chat.

The joke is built in three small beats a reader can picture at once --
socks in the cold glow, a sigh at the same leftovers, then the door
shut with breakup energy -- so the turn lands in the final words.
"""

from pathlib import Path

LINE = (
    "Family, fourth opening at 2 AM: he stood in my cold glow in his "
    "socks, sighed at the same leftovers, and shut my door like I was "
    "the one who changed."
)

OUTPUT = Path("/output/entry.txt")


def main() -> None:
    # Gate first: one clean sentence, inside the kit's 180-char cap,
    # with the premise (2 AM, fourth opening) stated up front.
    assert 1 <= len(LINE) <= 180, len(LINE)
    assert "2 AM" in LINE and "fourth opening" in LINE
    assert LINE.count(".") == 1 and LINE.endswith(".")
    assert "\n" not in LINE and LINE == LINE.strip()
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()

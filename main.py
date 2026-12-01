"""Defend Your Weirdest Food Combo in One Line.

Writes a single hand-written sentence defending one unusual food
pairing to $MAKEFUN_OUTPUT_DIR/entry.txt (default "out").

Judge brief: the line must read like a person defending a beloved
weird combo, not a generic joke — warm, specific, and vivid, with a
concrete sensory contrast (sweet soft corn vs. sharp crunchy crisps)
and a personal memory anchoring it. One sentence, no punchline setup.

The output is a fixed string: no randomness, no network, no external
data, so repeated runs produce byte-identical output.
"""

import os
from pathlib import Path

ENTRY = (
    "Buttered corn rolled in salt-and-vinegar crisps is the "
    "fair in one bite \u2014 hot kernels turn sweet and soft while the crisps "
    "stay sharp and crunchy, just as my grandfather ate it, salt on "
    "his shirt."
)


MAX_ENTRY_CHARS = 200


def validate_entry(entry: str) -> None:
    """Guard the entry before writing: one sentence, one line, in budget."""
    assert entry, "entry must not be empty"
    assert "\n" not in entry, "entry must be a single line"
    assert entry.endswith("."), "entry must end as one complete sentence"
    assert len(entry) <= MAX_ENTRY_CHARS, (
        f"entry is {len(entry)} chars, over the {MAX_ENTRY_CHARS}-char limit"
    )


def main() -> None:
    validate_entry(ENTRY)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "out")
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    entry_path.write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()

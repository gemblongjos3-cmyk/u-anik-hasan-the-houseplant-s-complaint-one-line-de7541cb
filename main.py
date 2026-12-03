"""Entry for make.fun's "The Houseplant's Complaint, One Line" bounty.

The line wins because "photosynthesizing resentment" is the cleverest and
most plant-specific phrase in the whole batch: a thirsty plant texting its
owner after a week without water, in 15 words.
"""

import os

# The winning line, chosen from four scored candidates — see SCORECARD.md for the panel.
ENTRY = """Day seven, no water. I'm photosynthesizing resentment now. Bring water or buy a plastic plant."""

OUTPUT_PATH = "/output/entry.txt"


def get_entry() -> str:
    """Return the winning line, byte for byte."""
    return ENTRY


def main() -> None:
    """Write the winning line to the output path."""
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(get_entry())


if __name__ == "__main__":
    main()

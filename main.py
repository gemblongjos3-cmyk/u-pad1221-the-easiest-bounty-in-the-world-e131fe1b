"""Entry for make.fun's "The Easiest Bounty in the World" bounty.

The program writes one entry to /output/entry.txt: exactly ONE word (more
than one word, or not a word at all, loses). Gate: 1-280 characters.
The entry below is the panel winner (see SCORECARD.md).

Why it wins the rubric: a single word that lands in one breath — it makes
the reader feel something through strangeness and surprise alone, with no
explanation or context needed to hit.
"""

import os

# Panel winner (scored 9,5/10): a single word that triggers a laugh and
# curiosity at once — strange, strong, unexpected.
ENTRY = 'Defenestration'

OUTPUT_PATH = "/output/entry.txt"


def get_entry() -> str:
    """Return the winning entry, byte for byte.

    Panel verdict: one word that triggers a laugh and curiosity at once —
    humour, strangeness, and surprise in a single breath.
    See SCORECARD.md for the full panel ranking.
    """
    return ENTRY


def main() -> None:
    """Write the winning entry to the output path."""
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(get_entry())


if __name__ == "__main__":
    main()

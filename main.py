"""Entry for make.fun's "The Easiest Bounty in the World" bounty.

Satu kata yang langsung memicu tawa dan rasa penasaran — aneh, kuat, dan tak terduga.
See SCORECARD.md for the panel.
"""

import os

# The winning entry, chosen from scored candidates — see SCORECARD.md for the panel.
ENTRY = 'Defenestration'

OUTPUT_PATH = "/output/entry.txt"


def get_entry() -> str:
    """Return the winning entry, byte for byte.

    Panel pick (9,5/10): Satu kata memicu tawa + rasa penasaran — humor, keanehan, kejutan dalam satu napas.
    See SCORECARD.md for the full panel.
    """
    return 'Defenestration'


def main() -> None:
    """Write the winning entry to the output path."""
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(get_entry())


if __name__ == "__main__":
    main()

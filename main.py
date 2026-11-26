"""The Robot Vacuum's Funniest Excuse — make.fun entry.

Writes one line to /output/entry.txt: the excuse a robot vacuum gives
for missing a spot.

The joke: the vacuum did not skip the dusty corner on purpose — the
spider living under the sofa is a paying tenant, and a robot vacuum
cannot evict anyone without paperwork. A machine owning up to its
failure, with a landlord problem instead of a suction problem.
"""

import os

ENTRY = (
    "I didn't miss that spot — the spider under the sofa pays rent, "
    "and eviction paperwork takes forever."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    # The gate allows 1-120 characters; fail loudly instead of
    # writing an entry the judge would never see.
    if not 1 <= len(ENTRY) <= 120:
        raise ValueError(f"entry must be 1-120 chars, got {len(ENTRY)}")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    # No trailing newline: the file must hold exactly the one line.
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()

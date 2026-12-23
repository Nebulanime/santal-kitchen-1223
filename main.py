#!/usr/bin/env python3
"""Deterministic entry writer for the Santal 33 kitchen-table bounty.

Writes the exact entry text to /output/entry.txt with no trailing
newline. Standard library only; no network or randomness.
"""

import os

# Exact entry text (906 characters, limit 1000).
ENTRY = "Santal 33-inspired, 100g: perfumer's alcohol 79.5g, sandalwood oil 6g, cedarwood oil 4.2g, ambrox 1.3g, cardamom oil 0.9g, iris/orris accord 1.2g, violet accord 0.6g, leather accord 1.8g, papyrus/cypriol oil 1.5g, dipropylene glycol 3g. With gloves and a 0.01g scale, sanitise a glass bottle and label it with the date. Dissolve ambrox in the alcohol in a warm-water bath (never flame), add DPG, then papyrus, leather, cedar and sandalwood; next iris and violet, cardamom last for its green sparkle. Swirl 2 minutes until clear. Seal and macerate 4 weeks cool and dark, shaking daily in week 1, then weekly; rest 1 more week, filter only if cloudy, then bottle. Expect cardamom first, powdery iris/violet, then creamy sandalwood over dry papyrus, leather, cedar and warm ambrox. Patch-test inside the elbow for 24 hours; stop if it stings, reddens or itches. Flammable; obey each supplier's skin-use limit."

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 1000


def validate(text):
    """Ensure the entry is non-empty and within the character limit."""
    if not text:
        raise ValueError("entry must be non-empty")
    if len(text) > MAX_CHARS:
        raise ValueError("entry must be at most 1000 characters")


def main():
    validate(ENTRY)
    # Derive the directory from OUTPUT_PATH so the two never drift apart.
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    # newline="" prevents any platform newline translation; the text
    # itself carries no trailing newline.
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()

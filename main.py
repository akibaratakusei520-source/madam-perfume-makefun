#!/usr/bin/env python3
"""How to Make Madam Moiselle Perfume.

Writes exactly one short DIY recipe -- an original 'inspired by'
recreation of the Madam Moiselle scent from its public notes -- to
/output/entry.txt.

The recipe covers the full profile in one breath: top notes (bergamot,
mandarin, orange blossom), heart (rose, jasmine, ylang, mimosa) and
base (patchouli, vanilla, vetiver, tonka, opoponax, musk), with
proportions in drops, a 48-hour rest, a 4-week maceration with daily
shaking, filtering and dilution to 20%, plus a patch test and a
no-flame safety note. Every note from the public profile is in there,
and every step can be followed at home with a bottle and patience.
"""

import os

# One line, 276 characters: inside the 1-280 character gate.
LINE = (
    "Macerate in 30ml perfumer\u2019s alcohol: 12 bergamot, 8 mandarin, "
    "6 orange blossom; add 6 rose, 5 jasmine, 3 ylang, 2 mimosa; rest "
    "48h. Add 4 patchouli, 3 vanilla, 2 vetiver, 2 tonka, 1 opoponax, "
    "3 musk; macerate 4 weeks, shake daily. Filter, dilute to 20%. "
    "Patch-test; no flame."
)

MAX_CHARS = 280


def main() -> None:
    text = " ".join(LINE.split())
    assert text, "recipe must not be empty"
    assert "\n" not in text, "recipe must be a single line"
    assert len(text) <= MAX_CHARS, f"recipe is {len(text)} chars, over the {MAX_CHARS} limit"
    # The gate reads /output/entry.txt as UTF-8 text; write the line
    # with no trailing newline so the file holds exactly the line.
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    print(f"{text} ({len(text)} chars)")


if __name__ == "__main__":
    main()

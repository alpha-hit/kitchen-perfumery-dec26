#!/usr/bin/env python3
"""Kitchen Perfumery: an inspired-by Black Opium recipe.

Writes one short recipe (<=1000 characters) for a small homemade
perfume batch built on the publicly known notes — black coffee,
vanilla, jasmine, orange blossom, pear, pink pepper, patchouli and
cedar — with grams per ingredient, mixing steps, maceration/curing
time and patch-test safety notes, to entry.txt in
MAKEFUN_OUTPUT_DIR if set, otherwise /output.
"""

import os

ENTRY = (
    "Midnight Roast (10g, ~15% perfume oil): base first - coffee "
    "absolute 0.45g, vanilla oleoresin 0.35g, patchouli 0.12g, "
    "cedarwood 0.10g; heart - jasmine absolute 0.18g, orange "
    "blossom 0.15g; top - pear accord 0.10g, pink pepper 0.05g; "
    "perfumer's alcohol 8.50g. Warm the sticky coffee/vanilla/"
    "patchouli/cedar in half the alcohol in a water bath at most "
    "40C, stir till clear, cool, add jasmine/orange blossom, then "
    "pear/pink pepper, top up alcohol. Seal dark 14 days, shake "
    "daily; rest 7 more days, chill 24h, paper-filter into an "
    "amber spray. Coffee:vanilla about 9:7 keeps it bitter-dark, "
    "vanilla rounding the edges, not sweetening it into a latte; "
    "pear/pink pepper lift only the first minutes. Patch-test the "
    "diluted spray inside the elbow for 24h; avoid broken or "
    "irritated skin and eyes, and check supplier IFRA limits "
    "before use in pregnancy or on children; stop if itching or "
    "redness. Inspired by public notes only, no proprietary formula."
)


def write_entry(text: str = ENTRY) -> str:
    """Write the recipe to entry.txt and return its path.

    Uses $MAKEFUN_OUTPUT_DIR when set, else /output; if that
    directory is not writable (e.g. running outside the grader),
    falls back to ./entry.txt so the text is never lost.
    """
    assert 1 <= len(text) <= 1000, "entry must be 1-1000 characters"
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(output_dir, exist_ok=True)
        output_path = os.path.join(output_dir, "entry.txt")
        with open(output_path, "w", encoding="utf-8") as f:
            f.write(text)
        return output_path
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as f:
            f.write(text)
        return "entry.txt"


def main() -> None:
    write_entry()
    print(ENTRY)


if __name__ == "__main__":
    main()

"""Weekend Coco-inspired perfume recipe.

Writes one short DIY recipe to /output/entry.txt (UTF-8, 1-800
characters). Pure standard library; deterministic output.
"""

from pathlib import Path

TEXT = (
    "Weekend Coco-Inspired Perfume (30 ml)\n"
    "You need: a clean 30 ml spray bottle, small funnel, 25 ml "
    "perfumer's alcohol (or 190-proof vodka), and these oils.\n"
    "1. Base first: patchouli 5 drops, vetiver 3, vanilla 6, "
    "white-musk fragrance oil 6. Swirl; this warm floor holds the scent.\n"
    "2. Heart: rose 8, jasmine 6, lychee fragrance oil 4. Swirl again "
    "for the rosy, fruity middle.\n"
    "3. Top, split for sparkle: FCF bergamot 6 and sweet orange 5 now; "
    "shake 30 seconds.\n"
    "4. Fill with the alcohol, shake, cap, and rest overnight in a dark "
    "cupboard - no long maceration.\n"
    "5. Next day add the second half: bergamot 6, sweet orange 5. "
    "Shake and spray.\n"
    "The split citrus top is my twist: half melds, half stays bright "
    "over the rose-jasmine heart and patchouli-vanilla-musk base. "
    "Patch-test first; keep away from flame and broken skin."
)

OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    assert 1 <= len(TEXT) <= 800, f"entry is {len(TEXT)} characters"
    assert TEXT.strip(), "entry must not be only whitespace"
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()

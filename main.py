"""Kitchen Perfumery: Inspired-by J'adore — make.fun entry.

Writes a short DIY perfume recipe (900 characters or fewer) to
/output/entry.txt, built only from the public notes: fruity top,
white-floral heart, warm musky base. Original inspired-by blend,
not the proprietary formula. Amounts total 30.0 g including the
alcohol carrier, so a beginner can weigh it in one sitting.
"""
import os

ENTRY = (
    "Inspired-by kitchen perfume, 30 g bottle (not the original). "
    "Weigh on a 0.01 g scale: base - musk 0.6 g, vanilla 0.5 g, "
    "cedarwood 0.4 g, blackberry 0.3 g; heart - jasmine 1.2 g, "
    "tuberose 0.9 g, lily-of-the-valley 0.7 g, freesia 0.5 g, "
    "rose 0.5 g, orchid 0.3 g, plum 0.3 g, violet 0.2 g; top - "
    "pear 0.8 g, melon 0.5 g, magnolia 0.6 g, peach 0.5 g, "
    "mandarin 0.4 g, bergamot 0.4 g; perfumer's alcohol 19.4 g. "
    "Stir base into alcohol first, then heart, then top, swirling "
    "gently between each layer. Cap, label with the date, macerate "
    "3 weeks in a cool dark cupboard, shaking daily the first week. "
    "Safety: patch-test one spray on the inner wrist and wait 24 "
    "hours before wearing; stop if it itches or reddens."
)


def main() -> None:
    if not 1 <= len(ENTRY) <= 900:
        raise ValueError("entry must be 1-900 characters")
    if "\n" in ENTRY:
        raise ValueError("entry must be a single block of text")
    # The brief names every note; refuse to run if one drops out.
    for note in ("pear", "melon", "magnolia", "peach", "mandarin",
                 "bergamot", "jasmine", "lily-of-the-valley",
                 "tuberose", "freesia", "rose", "orchid", "plum",
                 "violet", "musk", "vanilla", "cedar", "blackberry"):
        if note not in ENTRY:
            raise ValueError(f"recipe is missing the {note} note")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    print(f"wrote /output/entry.txt ({len(ENTRY)} characters)")


if __name__ == "__main__":
    main()

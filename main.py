import os

ENTRY = """Good Girl, Inspired - 100g Whole-Gram Batch
Cosmetic-grade fragrance oils, perfumer's alcohol, 1g kitchen scale: alcohol 84g; tuberose 3g; jasmine sambac 3g; almond 2g; coffee 2g; cacao 2g; tonka bean 2g; vanilla 2g. Check: 84+3+3+2+2+2+2+2=100g.
Bright tuberose-jasmine is the biggest heart, coffee-cacao darkens the middle, almond, tonka and vanilla form the sweet base.
1. Tare a clean, dry 120ml bottle. Add oils base-first: vanilla, tonka bean, cacao, coffee, almond, tuberose, jasmine sambac, swirl after each.
2. Add half the alcohol, cap, shake 20 seconds; add the rest, shake again. Sniff: flowers first, coffee-cacao behind, sweetness last.
3. Label the date. Macerate sealed, cool and dark, 14 days; shake daily 7 days. Sniff day 7 and 14; wear only after day 14.
4. Patch test: 1 drop inside elbow, wait 24 hours; skip if red, itchy or sore. Keep from eyes, broken skin, flames, children; never use oils undiluted.
Next batch, one change: if too sweet, move 1g vanilla to coffee."""


def main() -> None:
    assert 1 <= len(ENTRY) <= 1000, "entry must fit the 1000-character gate"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")


if __name__ == "__main__":
    main()

"""Write exactly one Coco Mademoiselle inspired-by recipe to /output/entry.txt.

The gate accepts UTF-8 text of 1 to 800 characters. This recipe is an
original inspired-by blend built from the fragrance's public notes:
Sicilian orange and bergamot on top, May rose, jasmine and lychee in
the heart, patchouli, vetiver, vanilla and white musk at the base.
"""
import os


RECIPE = """Sunrise Over Rue Cambon — 10 ml inspired-by (~18%)
Original blend from Coco's public notes, not the commercial formula. In ml (20 drops ≈ 1 ml).
Need: 10 ml bottle, 8 ml perfumer's alcohol, 0.2 ml water; oils: bergamot FCF, orange, rose, jasmine, litchi, patchouli, vetiver, vanilla, white musk.
Base first: patchouli .20, vetiver .10, vanilla .15, musk .15. Heart: rose .25, jasmine .20, litchi .10. Top: bergamot .25, orange .20 (oils 1.80 ml).
Add alcohol then water, cap, roll 30s. Macerate 14 days dark, rolling daily 3 days. Judge on blotter/skin after 10 min.
Fixes (1 drop, rest 48h): sharp +vanilla, sweet +bergamot, fades +patchouli, earthy +rose.
Bright citrus, rose heart, clean patchouli-vanilla trail, 4–6h. Patch-test 24h; FCF is sun-safe. Keep from flames, children. Not for sale."""


def main():
    assert 1 <= len(RECIPE) <= 800, len(RECIPE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(RECIPE)
    # Read back and confirm the bytes on disk are exactly the recipe:
    # the grader reads entry.txt, so a silent write error must fail loudly.
    with open("/output/entry.txt", "r", encoding="utf-8") as f:
        assert f.read() == RECIPE


if __name__ == "__main__":
    main()

"""Write exactly one Coco Mademoiselle inspired-by recipe to /output/entry.txt.

The gate accepts UTF-8 text of 1 to 800 characters. This recipe is an
original inspired-by blend built from the fragrance's public notes:
Sicilian orange and bergamot on top, May rose, jasmine and lychee in
the heart, patchouli, vetiver, vanilla and white musk at the base.
"""
import os


RECIPE = """Sunrise Over Rue Cambon (10 ml, beginner)
Original inspired-by blend. You need: a 10 ml spray bottle, 7 ml perfumer's alcohol or vodka, 1 ml distilled water, 2 drops glycerin, oils: bergamot, Sicilian orange, May rose, jasmine, lychee, patchouli, vetiver, vanilla, white musk.
Mix in order, base first: patchouli 4 drops, vetiver 2, vanilla 3, white musk 3. Heart: May rose 5, jasmine 4, lychee 2. Top: bergamot 5, Sicilian orange 4.
Add alcohol, water, glycerin. Cap, roll in your palms 30 seconds. Rest 7 days in a dark cupboard, rolling daily. Spray a wrist, wait 10 minutes: too sharp, add 1 drop vanilla; too soft, add 1 drop bergamot.
Bright citrus opens, May rose and jasmine glow mid-way, patchouli-vanilla leaves a clean warm trail. Patch-test first; keep from flames, eyes, children."""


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

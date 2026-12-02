"""Entry for the make.fun contest 'One Pound, One Perfect Banana Cake'.

Running this program writes a single self-contained banana cake recipe,
measured in pounds with gram equivalents, out to entry.txt.
"""

import os

ENTRY = (
    "Five-Pound Banana Cake. 1 lb (454 g) flour, 1 lb (454 g) butter, "
    "1 lb (454 g) sugar, 1 lb (454 g) eggs (about 9), 1 lb (454 g) very "
    "ripe bananas (about 4), mashed. Oven 170°C (325°F); butter and line "
    "a deep 23 cm tin. Beat butter and sugar pale, 4 min. Add eggs one at "
    "a time, fold in flour, then bananas. Bake 60–70 min until a skewer "
    "comes out clean. Cool 15 min in the tin. Variations: swap 100 g flour "
    "for cocoa; add 100 g chocolate chips and walnuts. Tips: black-spotted "
    "bananas only — green ones taste of nothing; stop mixing once the "
    "flour is in, or the crumb goes tough; middle shelf for an even rise, "
    "and tent with foil if the top colours before 50 min — this dense cake "
    "bakes slowly."
)

LIMIT = 1000


def run():
    """Write the recipe to entry.txt, checking it fits the character cap."""
    text = ENTRY.strip()
    assert 1 <= len(text) <= LIMIT, "entry length must stay within 1 to 1000 characters"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    run()

# The judges only ever read entry.txt; this script exists to produce it.

"""F2, Chapter 7, fig:cry-more-than-hundred. A yield of 112 percent, and the same crystals when they are dry."""

from _f2_07 import GOOD, PUSH, WATER, heap
from _f2_07_clean import PRODUCT

from _f2_04 import scale  # isort: skip

from chb.figlib import WIDE, figure

BEST, WET, DRY = 2.00, 2.24, 1.72
assert round(100 * WET / BEST) == 112 and round(100 * DRY / BEST) == 86


@figure("f2-07-more-than-hundred-again", size=(WIDE, 2.1), panels=2, kind="apparatus",
        alt="Two pictures of the same heap of crystals on a scale. Left the heap has drops of water on it, the scale shows 2.24 grams, and below stands 112 percent. Right it is dry, the scale shows "
            "1.72 grams, and below stands 86 percent.")
def yields(a, b):
    for c, m, wet, colour in ((a, WET, True, PUSH), (b, DRY, False, GOOD)):
        c.view(-3.4, 3.4, -1.2, 4.1)
        top = scale(c, 0, 0, f"{m:.2f} g", w=4.4, h=1.2)
        heap(c, 0, top, 2.6, 0.95, colour=PRODUCT)
        if wet:
            for x, y in ((-0.85, 0.42), (-0.3, 0.85), (0.35, 0.8), (0.9, 0.38), (0.05, 0.4)):
                c.circle((x, top + y), 0.13, fill=WATER, color=None)
        c.text((0, 3.6), "just filtered" if wet else "two days later", gap=0)
        c.text((0, -0.65), f"{100 * m / BEST:.0f} \\% of 2.00 g", gap=0, color=colour)

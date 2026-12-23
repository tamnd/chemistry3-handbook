"""S15, Chapter 8, fig:yld-four-places. Four places where the missing part of a product can be."""

from _s15 import MARK, STRUT, WATER, page, spoon
from _s15_08 import OTHER, cloud, dust, glass, lump

from chb.figlib import FULL, figure, tint


@figure("s15-08-four-places", size=(FULL, 2.15), kind="drawing",
        alt="Four pictures. 1, on the things: a spoon and the wall of a glass with powder on them. 2, in the water: a glass with clear water and a few dots in it. 3, not reacted: a lump cut open, its middle is still the start. "
            "4, another product: a cloud of a second gas. Under 1 and 2 stands: the product is there. Under 3 and 4: the product has never formed.")
def f(c):
    page(c, FULL, 2.15)
    for k in range(4):
        c.rounded_rect(0.2 + 3.3 * k, 1.05, 3.3 + 3.3 * k, 5.2, 0.12, color="muted", width=0.7)
        c.text((1.75 + 3.3 * k, 4.8), STRUT + ("1. on the things", "2. in the water", "3. not reacted yet", "4. something else")[k])
    glass(c, 1.1, 1.4, 1.1, 1.6)
    dust(c, 0.6, 1.5, 0.75, 2.8, 14, seed=3)
    dust(c, 1.45, 1.5, 1.6, 2.8, 14, seed=5)
    spoon(c, 1.2, 3.65, 1.75)
    glass(c, 5.05, 1.4, 1.9, 2.4, 0.7)
    for x, y in ((4.45, 1.8), (4.8, 2.5), (5.3, 1.9), (5.6, 2.65), (5.15, 2.8), (5.7, 1.65)):
        c.circle((x, y), 0.06, n=12, width=0.5, color=WATER, fill=tint(WATER, 0.2))
    lump(c, 8.35, 2.75, 1.05)
    c.text((8.35, 2.75), STRUT + "start")
    c.text((8.35, 1.55), STRUT + "outside: product")
    cloud(c, 11.65, 2.9, 2.4, 1.6, ("another", "product"), OTHER)
    for a, b, words in ((0.2, 6.6, "The product is there."), (6.8, 13.2, "The product has never formed.")):
        c.path([(a, 0.9), (a, 0.75), (b, 0.75), (b, 0.9)], color=MARK, width=1.1)
        c.text(((a + b) / 2, 0.38), STRUT + words, color=MARK)

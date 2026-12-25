"""M1, Chapter 13, fig:hrd-folded-and-tangled. Plates of folded chains with a tangle between them."""

import random

from _m1_13 import CRYSTAL, LOOSE, chain, page, plate, strand, tangle, words

from chb.figlib import FULL, figure


@figure("m1-13-folded-and-tangled", size=(FULL, 2.5), kind="particles",
        alt="Three thin upright plates stand side by side. In each one a chain goes to and fro in straight passes with folds at both faces of the plate. The space between the plates is full of bent chains, and "
            "some of them go into two plates.")
def folded(c):
    page(c, FULL, 2.5)
    y0, gap, passes, thick = 0.75, 0.21, 21, 1.35
    left = (1.1, 5.55, 10.0)
    for x in left:
        plate(c, y0, x, thick, gap, passes, sideways=True)
    dice = random.Random(21)
    for a in left[:-1]:
        for k in range(8):
            p = (a + thick + 0.1, y0 + gap * (2 * k + 2 + k % 2))
            q = (a + 4.45 - 0.1, y0 + gap * dice.randrange(0, passes))
            c.path(strand(p, q, 4.9 + dice.uniform(0, 1.2), seed=300 + k + int(10 * a), waves=5), color=LOOSE, width=1.0)
        tangle(c, (a + thick + 0.25, y0 - 0.05, a + 4.2, y0 + gap * passes), 4, 40, seed=int(10 * a))
    for a, b, s in ((0.15, 0.85, 2), (11.6, 12.9, 3)):
        tangle(c, (a, y0 - 0.05, b, y0 + gap * passes), 4, 36, seed=s)
    c.brace((left[1], y0 + gap * passes + 0.05), (left[1] + thick, y0 + gap * passes + 0.05), color=CRYSTAL)
    words(c, left[1] + thick / 2, y0 + gap * passes + 0.75, "plate, 10 to 20 nm", CRYSTAL)
    words(c, left[0] + thick + 1.5, y0 + gap * passes + 0.75, "tangle", LOOSE)

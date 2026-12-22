"""P2, Chapter 11, fig:ele-zinc-in-copper. A strip of zinc in blue copper sulfate solution, at three times."""

import random

from _p2_11 import BLUE, COPPER, ZINC, glass, liquid, plate

from chb.figlib import FULL, MARK, figure

COLOURS = "real"   # dark mode of the site keeps them

W, H = 2.7, 2.9


def beaker(c, x, k, coat):
    """The strip stands in the liquid. k is the share of white in the blue, coat the thickness of the brown layer."""
    liquid(c, x, 0, x + W, 2.2, BLUE, k)
    glass(c, x, 0, x + W, H)
    x0, x1 = x + 1.1, x + 1.6
    plate(c, x0, 0.25, x1, 3.7, ZINC)
    if coat:
        rnd = random.Random(4)
        edge = [y / 12 for y in range(3, 26)]
        left = [(x0 - coat * (0.5 + rnd.random()), y) for y in edge]
        right = [(x1 + coat * (0.5 + rnd.random()), y) for y in reversed(edge)]
        c.path([(x0, 0.2), *left, (x0, 2.12), (x1, 2.12), *right, (x1, 0.2)], closed=True, width=0.4, color=COPPER,
               fill=COPPER, layer=MARK)
        for _ in range(int(60 * coat)):         # crumbs that fell off
            c.circle((x + 0.3 + 2.1 * rnd.random(), 0.07), 0.05, color=None, fill=COPPER, layer=MARK)


@figure("p2-11-zinc-in-copper", size=(FULL, 2.35), kind="drawing",
        alt="Three beakers with the same strip of grey zinc in a blue liquid. At first the strip is grey and the liquid "
            "deep blue. Later the part of the strip in the liquid has a thin brown coat and the blue is paler. At the "
            "end the coat is thick, brown crumbs lie on the floor of the beaker, and the liquid is almost clear.")
def zinc_in_copper(c):
    for i, (k, coat, words) in enumerate(((0.35, 0, "at the start"), (0.65, 0.09, "later"), (0.95, 0.24, "at the end"))):
        beaker(c, i * 4.6, k, coat)
        c.text((i * 4.6 + W / 2, -0.4), words)
    c.text((2.0, 3.5), "zinc", pos="right")
    c.text((4.6 + 2.0, 3.5), "zinc", pos="right")
    c.segment((9.2 + 1.85, 1.5), (9.2 + 3.0, 1.9), color="ink", width=0.5, layer=MARK)
    c.text((9.2 + 3.05, 1.95), "copper", pos="right", gap=1)

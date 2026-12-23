"""O1, Chapter 11, fig:cjg-one-long-cloud. The two full levels of the pi electrons of buta-1,3-diene."""

import math

from _o1_11 import mol, page, words

from chb.figlib import FULL, figure, models

H = 2.3
COLOURS = "real"
# The simple model of a row of four: the part of atom j in the level k is sqrt(2/5) sin(jk pi/5)
LOW, HIGH = ([math.sqrt(2 / 5) * math.sin(j * k * math.pi / 5) for j in (1, 2, 3, 4)] for k in (1, 2))
assert [round(v, 2) for v in LOW] == [0.37, 0.60, 0.60, 0.37] and [round(v, 2) for v in HIGH] == [0.60, 0.37, -0.37, -0.60]


@figure("o1-11-one-long-cloud", size=(FULL, H), aspect="auto", kind="orbital",
        alt="Buta-1,3-diene twice, a flat zigzag of four carbon atoms with a ball above and a ball below each. On the left all balls above "
            "have one colour. On the right the balls of the third and fourth atom have changed their colours, so there is a break in the middle.")
def cloud(c):
    page(c, FULL, H)
    m = mol("buta-1-3-diene")
    for x, k, a, b in ((3.4, LOW, "the lowest level", "one cloud over all four"), (10.0, HIGH, "the next level", "a break in the middle")):
        models.pi_orbital(c, m, k, turn=12, tilt=-62, scale=0.98, at=(x, 3.45))
        words(c, x, 1.0, a)
        words(c, x, 0.5, b, "mutedtext")

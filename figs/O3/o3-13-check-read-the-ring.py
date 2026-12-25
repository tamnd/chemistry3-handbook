"""O3, Chapter 13: check read the ring."""

from _o3_13 import IN, camera, model, number, page, words
from chb.figlib import FULL, figure


@figure("o3-13-check-read-the-ring", size=(FULL, 2.15), aspect="auto", kind="graph",
        alt="Three maps of the speed of an ion X. 1: a strong spot at the right edge. 2: a disc in the middle, the same on all "
            "sides. 3: a strong spot at the left edge.")
def check_read_the_ring(c):
    page(c, FULL, 2.15)
    for k, (shape, spots) in enumerate((("", [(0.92, 27, 0, 1.0)]), ("disc", ()), ("", [(0.92, 27, 180, 1.0)]))):
        x = 2.55 + 4.4 * k
        camera(c, x, 2.4, 1.6, shape, spots)
        number(c, x - 1.5, 4.35, str(k + 1), r=0.22)
        c.arrow((x - 0.55, 4.35), (x + 0.55, 4.35), color=IN, width=1.6)
        words(c, x + 0.7, 4.35, "partner", IN, pos="right")
    model(c, 13.2, 0.3)

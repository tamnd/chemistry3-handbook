"""M1, Chapter 4, fig:stg-thread-becomes-strong. The chains in a thread before and after somebody pulls it."""

import random

from _m1 import CRYSTAL, walk
from _m1_04 import LOOSE, coil, page, words

from chb.figlib import BACK, FULL, figure


@figure("m1-04-thread-becomes-strong", size=(FULL, 2.3), kind="three-views",
        alt="Left: a short thick piece of thread with chains that bend in all directions. An arrow leads to the right: a long thin piece, in which the chains run along the thread and lie side by side.")
def thread(c):
    page(c, FULL, 2.3)
    dice = random.Random(12)
    c.polygon([(0.4, 1.3), (3.6, 1.3), (3.6, 4.5), (0.4, 4.5)], fill="#F4E3BE", color=LOOSE, width=1.0, layer=BACK)
    for k in range(9):
        a, b = 0.5 + 0.75 * (k % 3), 1.4 + 0.75 * (k // 3)
        c.path(coil(75, (a, b, a + 1.5, b + 1.5), dice, step=0.1, turn=0.75), color=LOOSE, width=1.0)
    c.arrow((3.95, 2.9), (4.95, 2.9), width=1.2)
    words(c, 4.45, 3.35, "pull")
    c.polygon([(5.4, 2.2), (13.1, 2.2), (13.1, 3.6), (5.4, 3.6)], fill="#F1E3F0", color=CRYSTAL, width=1.0, layer=BACK)
    for k in range(9):
        y = 2.32 + 0.145 * k
        x0 = 5.5 + 0.25 * (k * 5 % 4)
        pts = [p for p in walk(75, (x0, y), step=0.1, turn=9, seed=k + 3, toward=0) if p[0] < 13.0]
        c.path([(p, y + 0.45 * (q - y)) for p, q in pts], color=CRYSTAL, width=1.0)
    words(c, 2.0, 0.65, "fresh from the melt")
    words(c, 9.25, 0.65, "drawn")

"""O1, Chapter 10, fig:alk-long-chain. Molecules of ethene beside a chain that is made of them."""

import math

from _o1_10 import GREY, HIGH, LOW, page, words

from chb.figlib import FULL, figure

H = 1.7


@figure("o1-10-long-chain-of-many", size=(FULL, H), kind="drawing",
        alt="Above, seven separate molecules of ethene, drawn as short double lines. Below, one zigzag chain of fourteen carbon atoms, in which the pairs that were one molecule are blue and the "
            "new bonds between them are ochre. Dots at the ends show that it goes on.")
def chain(c):
    page(c, FULL, H)
    u, x0, y0 = 0.76, 1.55, 1.35
    dx, dy = u * math.cos(math.radians(30)), u * math.sin(math.radians(30))
    pts = [(x0 + dx * k, y0 + (dy if k % 2 else 0)) for k in range(14)]
    for k in range(13):
        c.segment(pts[k], pts[k + 1], color=LOW if k % 2 == 0 else HIGH, width=1.3)
    for k in range(0, 14, 2):
        (a, b), (p, q) = pts[k], pts[k + 1]
        n = (-dy / u * 0.06, dx / u * 0.06)
        for s in (-1, 1):
            c.segment((a + s * n[0], b + 1.75 + s * n[1]), (p + s * n[0], q + 1.75 + s * n[1]), color=LOW, width=1.1)
    for x in (pts[0][0] - 0.4, pts[-1][0] + 0.4):
        for j in (-1, 0, 1):
            c.circle((x + 0.14 * j, y0 + dy / 2), 0.03, fill="ink", color="ink", width=0.2)
    words(c, 12.0, 3.3, "ethene", LOW)
    words(c, 12.0, 1.75, "a chain:", GREY)
    words(c, 12.0, 1.33, "new bonds", HIGH)
    words(c, 6.3, 0.45, "each molecule gives two carbon atoms", GREY)

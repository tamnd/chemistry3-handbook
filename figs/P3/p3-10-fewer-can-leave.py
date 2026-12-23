"""P3, Chapter 10, fig:mix-fewer-can-leave. The surface of pure B and of a mixture with half B."""

from _p3 import page
from _p3_10 import FIRST, SECOND, ball, key, tint

from chb.figlib import FULL, figure

H = 2.7
R0 = 0.27
MIXED = ("BABBABAA", "ABABABBA", "BAABBABA")


@figure("p3-10-fewer-can-leave", size=(FULL, H), kind="particles",
        alt="Two surfaces of a liquid with eight places each. Left, pure B: eight molecules of B at the surface, four leave and four come back. "
            "Right, half A and half B: four of B at the surface, two leave and two come back, one of them above a molecule of A. There are half "
            "as many B in the vapour.")
def fewer(c):
    page(c, FULL, H)
    for k, rows in enumerate((("B" * 8,) * 3, MIXED)):
        x0 = 0.45 + 6.7 * k
        x = [x0 + 0.42 + 0.7 * i for i in range(8)]
        c.path([(x0, 0.95), (x0 + 5.74, 0.95), (x0 + 5.74, 2.95), (x0, 2.95)], color=None, closed=True, fill=tint(SECOND, 0.88))
        c.path([(x0, 5.6), (x0, 0.95), (x0 + 5.74, 0.95), (x0 + 5.74, 5.6)], width=1.0)
        for j, row in enumerate(rows):
            for i, s in enumerate(row):
                ball(c, (x[i], 2.62 - 0.6 * j), FIRST if s == "B" else SECOND, R0, s)
        out, back = ((0, 2, 4, 6), (1, 3, 5, 7)) if k == 0 else ((2, 5), (0, 7))
        for i in out:
            ball(c, (x[i], 4.75), FIRST, R0, "B")
            c.arrow((x[i], 3.0), (x[i], 4.35), color=FIRST, width=1.1)
        for i in back:
            ball(c, (x[i], 4.2), FIRST, R0, "B")
            c.arrow((x[i], 3.85), (x[i], 3.05), color="muted", width=1.1, dash="dashed")
        c.text((x0 + 2.87, 6.35), ("pure B: pressure $p^*$", r"half B: pressure $\frac{1}{2}\,p^*$")[k])
    c.arrow((4.0, 0.42), (4.7, 0.42), color=FIRST, width=1.1)
    c.text((4.75, 0.42), "leaves", pos="right")
    c.arrow((7.2, 0.42), (7.9, 0.42), color="muted", width=1.1, dash="dashed")
    c.text((7.95, 0.42), "comes back", pos="right")

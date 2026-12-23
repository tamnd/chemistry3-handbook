"""P3, Chapter 10, fig:mix-why-solids-count-one. One more unit on a small heap and on a large heap of one crystal."""

from _p3 import GIBBS, page
from _p3_10 import FIRST, SECOND, ball

from chb.figlib import FULL, figure

H = 2.15
R0, S = 0.19, 0.4


@figure("p3-10-why-solids-count-one", size=(FULL, H), kind="particles",
        alt="Two pieces of one crystal in rows, a small one with 23 units and a large one with 58. One brown unit comes to each, at a corner of an unfinished row. "
            "In both it gets the same two neighbours. The level of the chemical potential is the same.")
def solids(c):
    page(c, FULL, H)
    for x0, rows, new in ((1.0, (6, 6, 6, 5), 3), (6.4, (12, 12, 12, 12, 10), 4)):
        for j, n in enumerate(rows):
            for i in range(n):
                near = (j == new and i == rows[new] - 1) or (j == new - 1 and i == rows[new])
                ball(c, (x0 + S * i, 1.6 + S * j), SECOND, R0)
                if near:
                    c.circle((x0 + S * i, 1.6 + S * j), R0, color="ink", width=1.6)
        p = (x0 + S * rows[new], 1.6 + S * new)
        ball(c, p, FIRST, R0)
        c.arrow((p[0] + 0.75, p[1] + 1.15), (p[0] + 0.12, p[1] + 0.26), color=FIRST, width=1.1)
        c.text((p[0] + 0.8, p[1] + 1.2), "one more", pos="above", color=FIRST)
        c.text((x0 + S * (rows[0] - 1) / 2, 0.85), ("a grain", "a large crystal")[new == 4])
        c.text((x0 + S * (rows[0] - 1) / 2, 0.3), r"the same $\mu$", color=GIBBS)

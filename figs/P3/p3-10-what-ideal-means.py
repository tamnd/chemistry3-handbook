"""P3, Chapter 10, fig:mix-what-ideal-means. Pure A, pure B and the mixture have the same forces."""

from _p3 import page
from _p3_10 import FIRST, SECOND, ball

from chb.figlib import FULL, figure

H = 2.2
GRIDS = (("AAAA", "AAAA", "AAAA"), ("BBBB", "BBBB", "BBBB"), ("ABBA", "BABA", "AABB"))


@figure("p3-10-what-ideal-means", size=(FULL, H), kind="particles",
        alt="Three boxes with twelve molecules each, joined to their neighbours by bars. The first box has only A, the second only B, the third six "
            "of A and six of B. All bars in all boxes have the same thickness, which is the simplest case of an ideal mixture.")
def ideal(c):
    page(c, FULL, H)
    for k, rows in enumerate(GRIDS):
        x0 = 0.45 + 4.4 * k
        c.rounded_rect(x0, 0.95, x0 + 3.75, 4.3, 0.08, color="ink", width=0.7)
        at = {(i, j): (x0 + 0.53 + 0.9 * i, 1.55 + 1.08 * j) for i in range(4) for j in range(3)}
        for (i, j), p in at.items():
            for q in ((i + 1, j), (i, j + 1)):
                if q in at:
                    c.segment(p, at[q], color="ink", width=2.0)
        for (i, j), p in at.items():
            s = rows[j][i]
            c.circle(p, 0.29, fill="white", color="white", width=0.5)
            ball(c, p, FIRST if s == "A" else SECOND, 0.28, s)
        c.text((x0 + 1.87, 4.85), (r"$x_{\mathrm{A}} = 1$", r"$x_{\mathrm{A}} = 0$", r"$x_{\mathrm{A}} = 0.5$")[k])
        c.text((x0 + 1.87, 0.45), ("pure A", "pure B", "the mixture")[k])

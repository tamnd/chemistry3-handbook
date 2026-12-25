"""F7, Chapter 12, fig:brk-rectangle. A square of four carbon atoms between the two rectangles that can come from it."""

from _f7 import mark
from _f7_12 import DARK, TURN, page

from chb.figlib import FULL, figure


@figure("f7-12-square-or-rectangle", size=(FULL, 2.5), kind="structure",
        alt="Three rings of four carbon atoms. Left, a rectangle with two short double bonds at the top and at the bottom and two long single bonds at the sides. Middle, a square with four equal bonds and a broken ring in it. Right, the rectangle turned by a quarter: the short double bonds are at the left and at the right. A bent arrow with the sign of a quarter turn leads from the left one to the right one.")
def rings(c):
    page(c, FULL, 2.5)
    for x, a, b in ((2.1, 0.92, 1.28), (6.75, 1.1, 1.1), (11.4, 1.28, 0.92)):
        at = (x, 2.55)
        pts = [(at[0] + s * a, at[1] + t * b) for s, t in ((-1, -1), (1, -1), (1, 1), (-1, 1))]
        for k in range(4):
            p, q = pts[k], pts[(k + 1) % 4]
            flat = k % 2 == 0
            short = (a < b and flat) or (b < a and not flat)
            if short:
                for d in (0.075, -0.075):
                    u = (0, d) if flat else (d, 0)
                    c.segment((p[0] + u[0], p[1] + u[1]), (q[0] + u[0], q[1] + u[1]), color=DARK, width=1.8)
            else:
                c.segment(p, q, color=DARK, width=1.8)
        if a == b:
            c.circle(at, 0.7, color=TURN, width=1.2, dash="dashed")
        for p in pts:
            c.circle(p, 0.27, fill="#475569", color="white", width=1.0)
            c.label(p, r"\mathrm{C}", pos="center", size="small", color="white")
    pts = [(2.1 + 9.3 * k / 40, 4.3 + 1.2 * (1 - (2 * k / 40 - 1) ** 2)) for k in range(41)]
    c.path(pts[:-1], color=TURN, width=1.4)
    c.arrow(pts[-3], pts[-1], color=TURN, width=1.4)
    mark(c, (6.75, 5.9), 4, r=0.2)
    for x, w in ((2.1, "one rectangle"), (6.75, "the square"), (11.4, "the other rectangle")):
        c.text((x, 0.45), w, size="small", tick=True)

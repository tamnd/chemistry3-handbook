"""F7, Chapter 6, fig:chr-lab-dots. The paper triangle of the lab with its six dots, and two of its patterns."""

from _f7 import page
from _f7_06 import PLACE, polar, six

from chb.figlib import FULL, figure


@figure("f7-06-lab-six-dots", size=(FULL, 2.6), kind="drawing",
        alt="Left a triangle with one corner to the right. Its side is 8 cm long. Six dots lie near its edges, each 2 cm from a corner, numbered against the clock: 1 and 2 at the right corner with 1 lower, 3 and 4 at the upper corner, 5 and 6 at the lower one. Beside it two small triangles: B with plus and minus in turn, and E with plus, nothing, minus, minus, nothing, plus.")
def dots(c):
    page(c, FULL, 2.6)
    at, r = (2.75, 3.4), 2.45
    six(c, at, r, (0,) * 6, dots=True, numbers=True)
    corner = [polar(r, a, at) for a in PLACE]
    top, low = corner[1], corner[2]
    c.arrow((top[0] - 0.4, low[1]), (top[0] - 0.4, top[1]), both=True, color="muted", width=1.0)
    c.text((top[0] - 0.95, at[1]), "8 cm", size="small")
    p, q = corner[0], top
    f = [(p[0] + t * (q[0] - p[0]) + 0.16, p[1] + t * (q[1] - p[1]) + 0.28) for t in (0, 0.25)]
    c.arrow(f[0], f[1], both=True, color="muted", width=1.0)
    c.text((5.35, 4.45), "2 cm", size="small")
    for x, name, marks in ((8.0, "B", (1, -1, 1, -1, 1, -1)), (11.6, "E", (1, 0, -1, -1, 0, 1))):
        six(c, (x, 3.5), 1.6, marks, dots=True)
        c.text((x + 0.1, 1.2), f"triangle {name}")
    c.text((2.9, 0.45), "the numbers of the dots")

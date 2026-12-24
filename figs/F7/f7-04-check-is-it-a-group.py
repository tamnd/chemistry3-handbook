"""F7, Chapter 4, fig:mtb-is-it. For the check: steps on a line of whole numbers."""

from _f7 import TURN, page
from _f7_01 import DARK

from chb.figlib import WIDE, figure

STEP = 1.15


@figure("f7-04-check-is-it-a-group", size=(WIDE, 1.0), kind="drawing",
        alt="A line with the whole numbers from minus 4 to 4. The odd numbers are in dark rings. A blue arrow leads from 0 to 3 and a second one from 3 back to minus 1.")
def line(c):
    page(c, WIDE, 1.0)
    x0, y = 5.4, 0.75
    c.arrow((0.3, y), (10.5, y), width=0.9, both=True)
    for k in range(-4, 5):
        x = x0 + STEP * k
        c.circle((x, y), 0.1, color=DARK, fill=DARK if k % 2 else "white", width=1.0)
        c.label((x, y - 0.42), str(k), pos="center", size="small")
    for a, b, h in ((0, 3, 0.75), (3, -1, 1.35)):
        n = 30
        pts = [(x0 + STEP * (a + (b - a) * t / n), y + 0.16 + 4 * h * (t / n) * (1 - t / n)) for t in range(n + 1)]
        c.path(pts, color=TURN, width=1.3, arrow="->")
        c.label((x0 + STEP * (a + b) / 2 - (0.5 if b < a else 0), y + h + (0.0 if b < a else -0.12) + 0.16 - 0.22), f"{b - a:+d}", pos="center", color=TURN, size="small")

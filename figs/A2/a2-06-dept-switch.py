"""A2, Chapter 6, fig:cnm-dept-switch. The ten lines of linalool from the list of record 1138 of the BMRB, each with the sign of its hydrogen atoms: the
still picture of interactive/dept-switch."""

from _a2 import CARBON, page
from _a2_06 import LINALOOL, even, hsign, spread, words

from chb.figlib import FULL, figure

H = 2.1


@figure("a2-06-dept-switch", size=(FULL, H), aspect="auto", kind="spectrum",
        alt="Ten lines of linalool with a sign above each: filled circles at 145.00 and 124.28, triangles downward at 111.70, 42.00 and 22.79, rings at 27.89, 25.72 and 17.71, crosses at 132.01 and 73.51.")
def switch(c):
    page(c, FULL, H)
    shifts = [v for v, _, _ in LINALOOL]
    s = even(c, (0.4, 13.06, 1.15, 4.0), shifts, 0.72, CARBON, ticks=(150, 100, 50, 0), left=160, mark=False)
    top = s.y(0.72)
    for (v, _, n), x in zip(LINALOOL, spread([s.x(v) for v in shifts], 0.5), strict=True):
        c.path([(s.x(v), top + 0.05), (x, top + 0.38)], color="muted", width=0.4)
        hsign(c, x, top + 0.62, n)
    for k, (n, name) in enumerate(((3, "CH$_3$"), (2, "CH$_2$"), (1, "CH"), (0, "C without H"))):
        x = 1.6 + 2.8 * k
        hsign(c, x, 4.9, n)
        words(c, x + 0.35, 4.9, name, pos="right", gap=0)

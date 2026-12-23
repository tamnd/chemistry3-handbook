"""S13, Chapter 10, fig:tre-radii-as-circles. A disc for each main group atom of the rows 1 to 5, all to one scale."""

from _s13 import page
from _s13_10 import RADIUS, ROWS, disc

from chb.figlib import FULL, figure

K = 0.0036
COLUMNS = (1, 2, 13, 14, 15, 16, 17, 18)


@figure("s13-10-radii-as-circles", size=(FULL, 3.55), kind="periodic-table",
        alt="The rows 1 to 5 of the table without the groups 3 to 12. Each atom is a disc to one scale with its radius in picometres. In each row the discs shrink from left to right, and "
            "in each column they grow downward. Rubidium, 220, is the largest, and helium, 28, is the smallest.")
def circles(c):
    page(c, FULL, 3.55)
    for g, x in zip(COLUMNS, range(8), strict=True):
        c.label((1.35 + 1.62 * x, 8.7), str(g), pos="center", size="footnotesize", color="muted")
    for n, names in ({1: "H He".split()} | ROWS).items():
        y = 8.1 - {1: 0, 2: 0.95, 3: 2.5, 4: 4.35, 5: 6.45}[n]
        c.label((0.2, y), str(n), pos="center", size="footnotesize", color="muted")
        for i, s in enumerate(names):
            x = 1.35 + 1.62 * (i if n > 1 else 7 * i)
            small = n == 1
            r = RADIUS[s] * K
            disc(c, x, y, r, "" if small else rf"\mathrm{{{s}}}", size="footnotesize")
            if small:
                c.label((x + r, y), rf"\mathrm{{{s}}}\ {RADIUS[s]}", pos="right", size="footnotesize")
            else:
                c.label((x, y - r), str(RADIUS[s]), pos="below", size="footnotesize", gap=1.2, color="muted")

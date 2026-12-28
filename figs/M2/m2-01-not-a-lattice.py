"""M2, Chapter 1, fig:cub-not-a-lattice. Marks on all ions of a layer of salt are no lattice; marks on every second ion are one."""

from _m2_01 import FULL, RIGHT, TWO, WRONG, W, ball, cross, hook, mark, page, panels, words
from chb.figlib import figure

D = 0.66


@figure("m2-01-not-a-lattice", size=(FULL, 2.15), kind="crystal",
        alt="Two pictures of a layer of salt. Left: a mark on every ion; the arrow to the right leads from a chloride ion to sodium, and from a sodium ion to chloride. Right: marks on the chloride ions only; both arrows lead from chloride to sodium.")
def f(c):
    page(c, FULL, 2.15)
    x = panels(c, (0.05, 6.75, W - 0.05), 0.1, 4.8, ("a mark on every ion", "a mark on every second ion"))
    y = 2.85
    for n, m in enumerate(x):
        for i in range(-4, 5):
            for j in range(-2, 3):
                na = (i + j) % 2
                p = (m + D * i, y + D * j)
                ball(c, p, "Na" if na else "Cl", 0.2 if na else 0.31, show="none")
                if n == 0 or not na:
                    mark(c, p, 0.06)
        for i, j in ((-2, 0), (1, 0)) if n == 0 else ((-2, 0), (1, 1)):
            c.arrow((m + D * i + 0.1, y + D * j), (m + D * (i + 1) - 0.02, y + D * j), color="white", width=4.0)
            c.arrow((m + D * i + 0.1, y + D * j), (m + D * (i + 1) - 0.02, y + D * j), color=TWO, width=2.0)
    cross(c, x[0] - 2.7, 0.62, 0.15)
    words(c, x[0] + 0.25, 0.62, "two different views to the right", WRONG)
    hook(c, x[1] - 2.3, 0.62, 0.15)
    words(c, x[1] + 0.25, 0.62, "the same view from each mark", RIGHT)

"""P6, Chapter 6, fig:oph-slow. A collision turns a molecule and leaves the spins as they are."""

from _p6_06 import EVEN, FULL, GREY, MANY, SMALL, STORE, arrow, h2, page, spin_arrow, words

from chb.figlib import figure


@figure("p6-06-why-so-slow", size=(FULL, 2.7), kind="drawing",
        alt="Before: two para molecules with opposed spins fly toward each other, both with J = 0. After: they fly apart, one still with "
            "J = 0, the other turns with J = 2. In both the spins are still opposed.")
def f(c):
    page(c, FULL, 2.7)
    c.segment((6.75, 0.9), (6.75, 6.2), color=GREY, width=0.5)
    words(c, 3.4, 6.35, "before", color=STORE)
    words(c, 10.1, 6.35, "after", color=STORE)
    for x, y, turn, way, j in ((1.5, 4.3, 60, (1.15, -0.55), 0), (5.2, 2.5, -20, (-1.15, 0.45), 0),
                               (8.4, 2.4, 60, (-0.9, -0.6), 0), (11.7, 4.2, -40, (1.0, 0.55), 2)):
        h2(c, x, y, False, turn=turn, r=0.42)
        n = (way[0] ** 2 + way[1] ** 2) ** 0.5
        a = (x + 0.95 * way[0] / n, y + 0.95 * way[1] / n)
        arrow(c, a, (a[0] + 0.62 * way[0], a[1] + 0.62 * way[1]), color=STORE, width=1.6)
        words(c, x, y - 1.25 if j == 0 else y - 1.45, f"$J={j}$", color=MANY if j else EVEN)
    for a in (75, 255):
        spin_arrow(c, 11.7, 4.2, 1.05, a, a + 85, color=MANY, width=1.5)
    words(c, 6.75, 0.35, "More turning, and the same spins: up and down, before and after.", size=SMALL, color=GREY)

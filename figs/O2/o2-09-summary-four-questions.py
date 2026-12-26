"""O2, Chapter 9, fig:bnz-summary. The four questions, each with a ring that passes and one that fails, and the numbers of the count."""

from _o2_09 import BRICK, WRONG, chain_ring, charge, cross, fused, hook, page, panel, sticks, words

from chb.figlib import FULL, figure

H = 3.3


@figure("o2-09-summary-four-questions", size=(FULL, H), aspect="auto", kind="story",
        alt="Four columns. Closed? Furan passes, the open chain fails. Flat? Naphthalene passes, the ring of eight fails. A p orbital on each atom? Pyridine passes, cycloheptatriene fails. The "
            "count? The ring of seven with a plus charge passes, cyclobutadiene fails. Below stand the numbers 2, 6, 10, 14.")
def summary(c):
    page(c, FULL, H)
    head = ("closed?", "flat?", "p on each atom?", "count?")
    a, b = 5.85, 3.0
    xs = [1.65 + 3.387 * k for k in range(4)]
    for x, t in zip(xs, head, strict=True):
        panel(c, x - 1.55, 4.55, x + 1.55, 7.15, BRICK, 0.94)
        panel(c, x - 1.55, 1.7, x + 1.55, 4.3, WRONG, 0.95)
        words(c, x, 7.75, t)
        hook(c, x + 1.22, 4.95, 0.17)
        cross(c, x + 1.22, 2.05, 0.14)
    sticks(c, xs[0], a, 5, (1, 3), {0: "O"}, 0.95, width=1.3)
    fused(c, xs[1], a, ("1-2", "3-4", "4a-8a", "5-6", "7-8"), 0.72, 1.3)
    sticks(c, xs[2], a, 6, (0, 2, 4), {0: "N"}, 0.88, width=1.3)
    p = sticks(c, xs[3], a - 0.15, 7, (1, 3, 5), None, 0.76, width=1.3)
    charge(c, p[0][0], p[0][1] + 0.27, "+")
    chain_ring(c, xs[0], b, 0.88, 1.3)
    sticks(c, xs[1], b, 8, (0, 2, 4, 6), None, 0.75, 112.5, width=1.3)
    p = sticks(c, xs[2], b - 0.05, 7, (1, 3, 5), None, 0.78, width=1.3)
    c.circle(p[0], 0.12, n=30, fill=WRONG, color=None)
    sticks(c, xs[3], b, 4, (0, 2), None, 1.05, 135, width=1.3)
    words(c, 6.73, 1.05, r"$4n + 2 \;=\; 2, \quad 6, \quad 10, \quad 14$", BRICK)
    words(c, 6.73, 0.4, "electrons in the ring of p orbitals", "muted")

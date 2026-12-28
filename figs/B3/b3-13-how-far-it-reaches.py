"""B3, Chapter 13, fig:sqc-how-far. The share of the chains that pass n letters, (1 - p)^n, for p = 0.002 and 0.005."""

from _b3_01 import plot, words
from _b3_12 import TO_RIGHT, page
from chb.figlib import FULL, figure


@figure("b3-13-how-far-it-reaches", size=(FULL, 2.6), aspect="auto", kind="graph",
        alt="Two falling curves of the share of chains that still grow, against the letter from 0 to 900. The upper one, for a stop in 500 letters, is at 82 percent at letter 100 and at 37 percent at letter 500. The lower one, for a stop in 200 letters, is at 61 and at 8 percent.")
def how_far(c):
    page(c, FULL, 2.6)
    at = plot(c, 1.6, 1.15, 8.6, 4.6, (0, 900), (0, 100), [0, 100, 300, 500, 700, 900], [0, 25, 50, 75, 100], "letters after the primer", "chains that still grow, percent")
    for p, ink in ((0.002, "#1E3A8A"), (0.005, TO_RIGHT)):
        c.path([at(n, 100 * (1 - p) ** n) for n in range(0, 901, 10)], color=ink, width=2.0)
        for n in (100, 500):
            v = 100 * (1 - p) ** n
            c.circle(at(n, v), 0.1, fill=ink, color="white", width=0.8)
            q = at(n, v)
            words(c, q[0] + 0.15, q[1] + 0.25, f"{v:.0f}", "right", ink)
        words(c, 10.5, 4.6 if p < 0.003 else 3.8, f"$p = {p}$", "right", ink)

"""B3, Chapter 13, fig:sqc-out-of-step. The share of the strands of one dot that are still in step after n rounds, (1 - f)^n."""

from _b3_01 import plot, words
from _b3_12 import TO_RIGHT, page
from chb.figlib import FULL, figure


@figure("b3-13-out-of-step", size=(FULL, 2.6), aspect="auto", kind="graph",
        alt="Three falling curves of the share of strands in step against the round from 0 to 300. For one strand in 500 that falls out in each round the curve ends at 55 percent. For one in 200 it goes through 78 percent at round 50, 47 at round 150 and 22 at round 300. For one in 100 it ends at 5 percent.")
def out_of_step(c):
    page(c, FULL, 2.6)
    at = plot(c, 1.6, 1.15, 8.6, 4.6, (0, 300), (0, 100), [0, 50, 100, 150, 200, 250, 300], [0, 25, 50, 75, 100], "round", "strands in step, percent")
    for f, ink in ((0.002, "#0F6868"), (0.005, "#1E3A8A"), (0.01, TO_RIGHT)):
        c.path([at(n, 100 * (1 - f) ** n) for n in range(0, 301, 5)], color=ink, width=2.0)
        words(c, 10.4, at(300, 100 * (1 - f) ** 300)[1] + 0.1, f"$f = {f}$", "right", ink)
        if f == 0.005:
            for n in (50, 150, 300):
                p = at(n, 100 * (1 - f) ** n)
                c.circle(p, 0.1, fill=ink, color="white", width=0.8)
                words(c, p[0] - 0.1, p[1] - 0.28, f"{100 * (1 - f) ** n:.0f}", "left", ink)

"""T6, Chapter 2, fig:rfd-how-little. Three positions of the interactive figure: the noise and the bend for a step of 5, 30 and 60 percent, order 2, error 1 percent."""

from _t6 import TANK, WRONG, page, plot, says, words
from _t6_02 import bar, bend, noise

from chb.figlib import FULL, figure


@figure("t6-02-how-little", size=(FULL, 3.3), kind="graph",
        alt="Three pairs of bars. For a step of 5 percent the noise is 28 percent and the bend near zero. For 30 percent the noise "
            "is 4.7 and the bend 3.1. For 60 percent the noise is 2.4 and the bend 18.")
def views(c):
    page(c, FULL, 3.3)
    at = plot(c, (1.4, 1.7, 12.6, 6.9), (0, 3), (0, 30), (), (0, 10, 20, 30), "", "share of the rate, percent")
    for k, x in enumerate((0.05, 0.30, 0.60)):
        n, b = 100 * noise(x), -100 * bend(x, 2)
        for j, (v, ink) in enumerate(((n, TANK), (b, WRONG))):
            p, q = at(k + 0.22 + 0.3 * j, 0), at(k + 0.48 + 0.3 * j, v)
            bar(c, *p, *q, ink)
            words(c, (p[0] + q[0]) / 2, q[1] + 0.25, f"{v:.1f}" if v < 9.95 else f"{v:.0f}", colour=ink)
            words(c, (p[0] + q[0]) / 2, 1.42, ("noise", "bend")[j], colour=ink)
        words(c, at(k + 0.5, 0)[0], 0.95, f"step of {100 * x:.0f} percent")
    says(c, 13.2, 0.35, "computed for order 2 and an error of 0.01")

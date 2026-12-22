"""P2, Chapter 6, fig:fas-ruled-out. Two one-step ideas, fixed by the first halving: one hits run 26, one misses."""

from _p2_06 import LEFT26, MARK, N2O5, T26, time26

from chb.figlib import FULL, figure
from chb.figlib import physics as pl

START, C0 = T26[0], LEFT26[0]
HALF = time26(C0 / 2) - START                          # min, the first half-life of the run
WRONG = "#8E2430"


def alone(t):
    """One molecule breaks alone: order 1."""
    return C0 * 0.5 ** ((t - START) / HALF)


def pairs(t):
    """Two molecules must meet: order 2, with the same first half-life."""
    return C0 / (1 + (t - START) / HALF)


assert pairs(T26[-1]) > 4 * LEFT26[-1] and max(abs(alone(T26) - LEFT26)) < 0.02 * C0


@figure("p2-06-ruled-out", size=(FULL, 2.7), panels=2, aspect="auto", kind="graph",
        alt="Two graphs with the same points of run 26. Left, the curve for a molecule that breaks alone goes through "
            "all points. Right, the curve for two molecules that must meet starts the same way, then stays far above "
            "the points.")
def ruled_out(c):
    for panel, law, colour, words in ((c[0], alone, MARK, "one molecule breaks alone"),
                                      (c[1], pairs, WRONG, "two molecules must meet")):
        pl.plot_frame(panel, 0, 70, 0, 300, x="t", y=r"p(\mathrm{N_2O_5})", xunit="min", yunit="mmHg",
                      xticks=range(0, 71, 20), yticks=range(0, 301, 100))
        panel.curve([(START + 0.5 * i, law(START + 0.5 * i)) for i in range(int(2 * (66 - START)))], color=colour,
                    width=1.4)
        for t, p in zip(T26, LEFT26, strict=True):
            panel.point((t, p), color=N2O5, r=2.0)
        panel.caption = words

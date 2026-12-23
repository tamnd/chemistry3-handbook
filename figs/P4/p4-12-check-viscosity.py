"""P4, Chapter 12, fig:cro-check-viscosity. Three invented reactions in liquids that get thicker."""

from _p4_12 import BACK, FULL, HIDDEN, USED, frame, page

from chb.figlib import figure

ETA = (1, 2, 3, 4, 5)
ROWS = (("A", USED, (1.0, 0.51, 0.33, 0.26, 0.20)), ("B", HIDDEN, (1.0, 0.99, 1.02, 0.98, 1.0)), ("C", BACK, (1.0, 1.24, 1.47, 1.66, 1.86)))


@figure("p4-12-check-viscosity", size=(FULL, 2.4), kind="graph",
        alt="Three rows of rings against the viscosity, from the same first point. Row A falls to one half at twice the viscosity and to one fifth at five "
            "times. Row B stays at 1. Row C rises to 1.9.")
def three(c):
    page(c, FULL, 2.4)
    f = frame(c, (0, 5.5), (0, 2), (1.8, 1.1, 12.3, 5.4))
    f.axes(r"\eta/\eta_1", "k/k_1", "", "", xticks=(0, 1, 2, 3, 4, 5), yticks=(0, 0.5, 1, 1.5, 2), yticklabels=["0", "0.5", "1", "1.5", "2"])
    for name, colour, row in ROWS:
        f.curve((ETA, row), color=colour, width=1.2)
        for x, y in zip(ETA, row, strict=True):
            f.point(x, y, color=colour, hollow=True, r=2.6)
        c.text(tuple(f(5, row[-1]) + (0.25, 0)), name, pos="right", gap=0, color=colour, size="large")
    assert all(abs(y * x - 1) < 0.05 for x, y in zip(ETA, ROWS[0][2], strict=True))

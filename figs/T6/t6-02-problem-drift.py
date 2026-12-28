"""T6, Chapter 2, fig:rfd-problem-drift. Seven rates in the order of their runs; runs 1, 4 and 7 have 0.40 mol/L."""

from _t6 import TANK, mol, page, plot, says, words
from _t6_02 import bar

from chb.figlib import FULL, figure


@figure("t6-02-problem-drift", size=(FULL, 3.2), kind="graph",
        alt="Seven bars in the order of the runs with the concentration under each. Runs 1, 4 and 7 at 0.40 mol/L are darker, and "
            "their rates fall from 0.0200 to 0.0183 and 0.0167.")
def views(c):
    page(c, FULL, 3.2)
    rows = [(0.40, 0.0200), (0.20, 0.0097), (0.60, 0.0282), (0.40, 0.0183), (0.80, 0.0354), (0.50, 0.0215), (0.40, 0.0167)]
    at = plot(c, (1.7, 2.0, 12.6, 6.8), (0, 7), (0, 0.04), (), (0, 0.01, 0.02, 0.03, 0.04), "", "rate, mol/(L min)", ytick=lambda v: f"{v:.2f}" if v else "0")
    for i, (v, r) in enumerate(rows):
        assert abs(r - 0.05 * v * 0.97 ** i) < 0.0002
        bar(c, *at(i + 0.2, 0), *at(i + 0.8, r), TANK, share=0.35 if v == 0.40 else 0.82)
        p = at(i + 0.5, r)
        words(c, p[0], p[1] + 0.25, f"{r:.4f}")
        words(c, p[0], 1.68, f"{i + 1}")
        words(c, p[0], 1.18, f"{v:.2f}", colour=TANK)
    words(c, 1.5, 1.68, "run", pos="left", colour="mutedtext")
    words(c, 1.5, 1.18, "c, mol/L", pos="left", colour=TANK)
    says(c, 13.2, 0.35, "invented rates")

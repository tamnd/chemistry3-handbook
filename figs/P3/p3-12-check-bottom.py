"""P3, Chapter 12, fig:ext-check-bottom. A valley to read."""

from _p3_12 import GIBBS, bottom, page, ph, valley

from chb.figlib import WIDE, figure

COLOURS = "real"
TILT = -2.5
assert round(bottom(TILT), 2) == 0.73


@figure("p3-12-check-bottom", size=(WIDE, 2.6), kind="graph",
        alt="The Gibbs energy of one mole of A and B over the share x of B. The curve starts at 0, falls to about minus 3.2 kJ near a share of 0.73 "
            "and climbs to minus 2.5 kJ at the right end.")
def check_bottom(c):
    page(c, WIDE, 2.6)
    f = ph.Frame(c, (0, 1), (-4, 0), box=(1.3, 0.9, 9.2, 5.8))
    f.axes("x", "G_\\mathrm{sys}", "", "kJ", xticks=[k / 10 for k in range(11)], xticklabels=["0", "", "0.2", "", "0.4", "", "0.6", "", "0.8", "", "1"],
           yticks=(-4, -3.5, -3, -2.5, -2, -1.5, -1, -0.5, 0), yticklabels=("−4", "", "−3", "", "−2", "", "−1", "", "0"))
    f.curve(lambda x: valley(x, TILT), 0, 1, color=GIBBS, width=2.0, n=400)

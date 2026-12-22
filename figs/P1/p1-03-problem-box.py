"""P1, Chapter 3, fig:lim-problem-box. Six molecules of NO and two of O2, before they react."""

from chb.figlib import figure
from chb.figlib import chem as ch

COLOURS = "real"

BEFORE = {"NO": 6, "O2": 2}
assert ch.react(BEFORE, {"NO": 2, "O2": 1}, {"NO2": 2}) == {"NO": 2, "NO2": 4}


@figure("p1-03-problem-box", size=(2.7, 1.8), kind="particles",
        alt="A box with six molecules of nitrogen monoxide, each one atom of nitrogen and one of oxygen, and two "
            "molecules of oxygen.")
def problem_box(c):
    ch.fill(c, ch.box(c, 0, 0, 7.5, 5.0), BEFORE, r=0.42, seed=5, gap=0.25)

"""I2, Chapter 3, fig:cis-problem-hand. Four ions along the axis of their blades. V has two blades and two chloride."""

from _i2_03 import number, page, panel, seen

from chb.figlib import FULL, figure


@figure("i2-03-problem-which-hand", size=(FULL, 1.65), aspect="auto", kind="molecule-3d",
        alt="Four ions seen along the axis, in one grey colour. In S and U the three blades run from near to far against the clock, in T with the clock. V has two "
            "blades that run with the clock, and its last two places hold chloride.")
def problem_which_hand(c):
    page(c, FULL, 1.65)
    for k, (name, turn, start, blades) in enumerate((("S", 60, 90, 3), ("T", -60, 100, 3), ("U", 60, 30, 3), ("V", -60, 90, 2))):
        x = 1.75 + 3.32 * k
        panel(c, x - 1.6, 0.1, x + 1.6, 4.1)
        seen(c, (x, 1.9), 1.2, turn, start=start, blades=blades, r=0.23, colour="#475569", out=0.32)
        number(c, (x - 1.32, 3.8), name)

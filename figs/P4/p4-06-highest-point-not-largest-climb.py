"""P4, Chapter 6, fig:nev-highest-point. The first climb is the larger one, and the second pass is the higher one."""

from _p4_06 import FORMED, FULL, HIDDEN, USED, control2, hills, page

from chb.figlib import figure

LEVELS = (0, 80, 60, 90, 20)
assert LEVELS[1] - LEVELS[0] > LEVELS[3] - LEVELS[2] and LEVELS[3] > LEVELS[1] and round(control2(LEVELS), 2) == 0.98


@figure("p4-06-highest-point-not-largest-climb", size=(FULL, 2.6), kind="energy-profile",
        alt="The energy profile A 0, first pass 80, B 60, second pass 90, C 20, in kJ/mol. A long blue arrow marks the climb of 80, a short brown one the climb of 30. "
            "A purple line runs level through the second pass at 90 and lies above the first pass.")
def highest(c):
    page(c, FULL, 2.6)
    f = hills(c, (1.2, 0.8, 12.6, 5.8), LEVELS, (-8, 105), yticks=(0, 20, 40, 60, 80, 100))
    c.path([f(0.1, 90), f(3.9, 90)], color=HIDDEN, width=0.9, dash="dashed")
    c.text(f(0.1, 90), "the highest pass", pos="above right", gap=2, color=HIDDEN)
    c.helper(f(0.3, 0), f(1, 0))
    c.arrow(f(1, 0), f(1, 80), color=USED, width=1.4)
    c.label(f(1, 38), "80", pos="right", gap=5, color=USED)
    c.helper(f(2, 60), f(3, 60))
    c.arrow(f(3, 60), f(3, 90), color=FORMED, width=1.4)
    c.label(f(3, 68), "30", pos="left", gap=5, color=FORMED)
    c.label(f(0, 0), "\\mathrm{A}", pos="above", gap=4)
    c.label(f(2, 60), "\\mathrm{B}", pos="below", gap=4, color=HIDDEN)
    c.label(f(4, 20), "\\mathrm{C}", pos="above", gap=4)

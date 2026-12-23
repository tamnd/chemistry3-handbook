"""P4, Chapter 6, fig:nev-composite-again. Up 80, down 20, up 30: the second pass lies 90 above A."""

from _p4_06 import BACK, FORWARD, FULL, HIDDEN, hills, page

from chb.figlib import figure

LEVELS = (0, 80, 60, 90, 20)
assert 80 - 20 + 30 == LEVELS[3]


@figure("p4-06-composite-again", size=(FULL, 2.75), kind="energy-profile",
        alt="An energy profile from A at 0 over a first pass at 80, a valley for B at 60 and a second pass at 90 to C at 20, in kJ/mol. Arrows show up 80, down 20, "
            "up 30, and a long arrow from the level of A to the second pass: 90.")
def composite(c):
    page(c, FULL, 2.75)
    xs = (0, 1, 2, 3, 4)
    f = hills(c, (1.2, 0.8, 12.6, 6.2), LEVELS, (-8, 100), xs=xs, yticks=(0, 20, 40, 60, 80, 100))
    c.helper(f(-0.3, 0), f(3.42, 0))
    c.helper(f(3, 90), f(3.42, 90))
    c.helper(f(1, 80), f(1.42, 80))
    c.arrow(f(3.36, 0), f(3.36, 90), color=HIDDEN, both=True)
    c.label(f(3.36, 38), "80 - 20 + 30 = 90", pos="left", gap=4, color=HIDDEN)
    c.arrow(f(0.3, 0), f(0.3, 80), color=FORWARD)
    c.label(f(0.3, 55), "80", pos="left", gap=4, color=FORWARD)
    c.arrow(f(1.42, 80), f(1.42, 60), color=BACK)
    c.label(f(1.42, 82), "20", pos="above", gap=2, color=BACK)
    c.helper(f(1.36, 60), f(2, 60))
    c.arrow(f(2.0, 60), f(2.0, 90), color=FORWARD)
    c.label(f(2.0, 82), "30", pos="left", gap=4, color=FORWARD)
    c.label(f(0, 0), "\\mathrm{A}", pos="above", gap=4)
    c.label(f(1.85, 60), "\\mathrm{B}", pos="below", gap=4, color=HIDDEN)
    c.label(f(4, 20), "\\mathrm{C}", pos="above", gap=4)

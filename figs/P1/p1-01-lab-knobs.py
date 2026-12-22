"""P1, Chapter 1, fig:ato-lab-knobs. The change of the number of molecules in a mole for a small change of each input."""

from _p1_01 import GRAIN, MARK

from chb.figlib import FULL, figure, tint

ROWS = (("radius of a grain, 3 percent larger", 100 * (1.03 ** -3 - 1)),
        ("difference of the densities, 3 percent larger", 100 * (1 / 1.03 - 1)),
        ("slope of the line, 3 percent steeper", 3.0),
        ("water 3 °C warmer", 100 * 3 / 293.15))
assert [f"{v:.1f}" for _, v in ROWS] == ["-8.5", "-2.9", "3.0", "1.0"]


@figure("p1-01-lab-knobs", size=(FULL, 1.95), kind="graph",
        alt="Four bars from a line at zero. The radius takes 8.5 percent off, the density 2.9 percent off, the slope adds 3 "
            "percent and the temperature adds 1 percent.")
def lab_knobs(c):
    u, step = 0.8, 1.0
    for i, (words, v) in enumerate(ROWS):
        y = -step * i
        c.text((-11.4 * u, y), words, pos="left")
        c.path([(0, y - 0.3), (v * u, y - 0.3), (v * u, y + 0.3), (0, y + 0.3)], closed=True, fill=tint(GRAIN, 0.5),
               color=GRAIN, width=0.8)
        c.label((v * u + (0.15 if v > 0 else -0.15), y), rf"{v:+.1f}\,\%", pos="right" if v > 0 else "left")
    c.segment((0, 0.55), (0, -3 * step - 0.55), width=1.0)
    c.text((0, 0.95), "change of the result", color=MARK)

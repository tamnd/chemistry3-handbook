"""F3, Chapter 1, fig:val-problem-zero-and-factor. Two standards and a box on a scale with a wrong zero and a wrong factor."""

from _f3_01 import LATER, MEAN, READ

from chb.figlib import WIDE, figure
from chb.figlib import physics as ph

FACTOR, ZERO, BOX = 1.02, 4.0, 300.0
SHOWN = [FACTOR * m + ZERO for m in (100, 500, BOX)]
assert [f"{r:.1f}" for r in SHOWN] == ["106.0", "514.0", "310.0"] and f"{SHOWN[2] - ZERO:.1f}" == "306.0"
assert f"{(SHOWN[1] - SHOWN[0]) / 400:.3f}" == "1.020"


@figure("f3-01-problem-zero-and-factor", size=(WIDE, 2.5), aspect="auto", kind="graph",
        alt="The display against the mass. A standard of 100 grams gives 106.0 grams and one of 500 grams gives 514.0. A horizontal dashed "
            "line at 310.0 grams belongs to a box whose mass is asked. A thin dashed line is a scale without a fault.")
def problem_zero_and_factor(c):
    f = ph.Frame(c, (0, 600), (0, 620))
    f.axes("", "", xticks=range(0, 601, 100), yticks=range(0, 601, 100), over=(0, 0))
    c.text(f(600, -95), "Mass (g)", pos="left", gap=0)
    c.text(f(0, 655), "Display (g)", pos="center", gap=0)
    c.path([f(0, 0), f(600, 600)], color="muted", width=0.9, dash="dashed")
    c.segment(f(0, SHOWN[2]), f(600, SHOWN[2]), color=LATER, width=1.1, dash="dashed")
    c.text(f(425, SHOWN[2] - 34), "box, 310.0 g", pos="right", gap=2, color=LATER)
    for m, r in zip((100, 500), SHOWN, strict=False):
        c.point(f(m, r), color=MEAN, r=3.2)
        c.text(f(m - 12, r + 34), f"{r:.1f} g", pos="left", gap=0, color=MEAN)
    c.text(f(560, 470), "no fault", pos="center", color="muted")
    assert READ

"""F3, Chapter 4, fig:tru-problem-name-the-target. Four sets of six fills of a 50 mL flask, for a problem."""

from _f3_04 import READ, deviation, mean

from chb.figlib import WIDE, figure
from chb.figlib import physics as ph

# Made-up volumes in mL. Sets 1 and 4 are wide, sets 1 and 3 are low.
SETS = [[49.62, 49.71, 49.83, 49.90, 49.99, 50.07], [49.94, 49.97, 49.99, 50.01, 50.03, 50.06],
        [49.78, 49.81, 49.83, 49.85, 49.87, 49.90], [49.76, 49.88, 49.95, 50.05, 50.14, 50.22]]
for _v, _m, _wide in zip(SETS, (49.853, 50.0, 49.84, 50.0), (True, False, False, True), strict=True):
    assert abs(mean(_v) - _m) < 0.001 and (deviation(_v) > 0.15) == _wide and (deviation(_v) < 0.05) != _wide


@figure("f3-04-problem-name-the-target", size=(WIDE, 2.1), aspect="auto", kind="graph",
        alt="Four rows of six dots over one axis from 49.6 to 50.3 millilitres, with a dashed line at 50.0. Row 1 goes from "
            "49.62 to 50.07, row 2 from 49.94 to 50.06, row 3 from 49.78 to 49.90, and row 4 from 49.76 to 50.22.")
def problem_name_the_target(c):
    f = ph.Frame(c, (49.58, 50.3), (0.3, 4.7))
    ticks = [49.6, 49.8, 50.0, 50.2]
    f.axes("", "", xticks=ticks, xticklabels=[f"{t:.1f}" for t in ticks], yticks=[], grid=False,
           yat=None, over=(0, 0))
    c.text(f(49.95, -0.75), "volume of one fill, mL", pos="center")
    c.path([f(50.0, 0.3), f(50.0, 4.6)], color="ink", width=0.9, dash="dashed")
    c.text(f(50.0, 4.75), "true volume", pos="above", gap=1)
    for k, v in enumerate(SETS):
        y = 4 - k
        c.segment(f(49.6, y), f(50.27, y), color="muted", width=0.4)
        c.text(f(49.58, y), f"set {k + 1}", pos="left", gap=5)
        for x in v:
            c.point(f(x, y), color=READ, r=2.4)

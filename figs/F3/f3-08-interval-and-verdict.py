"""F3, Chapter 8, fig:two-interval-and-verdict. Five comparisons of two machines, as ranges and as verdicts (made-up numbers)."""

from _f3_08 import GAP, MADE, OTHER

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

CASES = [(0.10, 0.062), (0.05, 0.45), (0.80, 3.60), (3.40, 0.80), (1.90, 1.75)]      # gap and half of the range, mL
VERDICTS = [abs(g) > h for g, h in CASES]
assert VERDICTS == [True, False, False, True, True]
assert all(abs(g) + h < 1 for g, h in CASES[:2]) and CASES[2][0] - CASES[2][1] < -1 and CASES[2][0] + CASES[2][1] > 1
assert CASES[3][0] - CASES[3][1] > 1 and 0 < CASES[4][0] - CASES[4][1] < 1


@figure("f3-08-interval-and-verdict", size=(FULL, 2.3), aspect="auto", kind="graph",
        alt="Five rows. Three verdicts read different and two read no difference. The ranges: a tiny one beside zero, a short one "
            "around zero inside the grey zone, one from minus 2.8 to 4.4, one from 2.6 to 4.2, and one from 0.2 to 3.7.")
def interval_and_verdict(c):
    f = ph.Frame(c, (-4.0, 7.6), (-0.4, 5.6))
    c.polygon([f(-1, 0), f(1, 0), f(1, 5.1), f(-1, 5.1)], fill="#E6E6E6", color="#E6E6E6", width=0.1)
    c.path([f(-3, 0), f(5, 0)], width=0.8)
    c.path([f(0, 0), f(0, 5.1)], width=0.6, color="muted", dash="dashed")
    for v in range(-3, 6):
        c.tick(f(v, 0))
        c.text(f(v, 0), str(v).replace("-", "\u2212"), pos="below", gap=3)
    c.text(f(1, -1.0), "gap, mL", pos="center")
    c.text(f(5.4, 5.35), "verdict", pos="right", gap=0)
    for k, ((g, h), yes) in enumerate(zip(CASES, VERDICTS)):
        y = 4.6 - 0.95 * k
        c.text(f(-3.4, y), str(k + 1), pos="center")
        c.segment(f(g - h, y), f(g + h, y), color=GAP, width=1.6)
        for v in (g - h, g + h):
            c.segment(f(v, y - 0.2), f(v, y + 0.2), color=GAP, width=1.0)
        c.point(f(g, y), color=GAP, r=2.0)
        c.text(f(5.4, y), "different" if yes else "no difference", pos="right", gap=0, color=MADE if yes else OTHER)

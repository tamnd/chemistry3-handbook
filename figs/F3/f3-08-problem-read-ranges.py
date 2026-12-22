"""F3, Chapter 8, fig:two-problem-read-ranges. Four gaps in the nitrate of two wells, with their ranges (made-up numbers)."""

from _f3_08 import GAP

from chb.figlib import WIDE, figure
from chb.figlib import physics as ph

CASES = [("(a)", 1.5, 7.5), ("(b)", 5.0, 2.0), ("(c)", 1.0, 0.7), ("(d)", 0.2, 1.0)]       # gap and half of the range, mg/L
assert CASES[0][1] - CASES[0][2] == -6 and CASES[0][1] + CASES[0][2] == 9 and CASES[1][1] - CASES[1][2] == 3 > 2
assert 0 < CASES[2][1] - CASES[2][2] and CASES[2][1] + CASES[2][2] < 2 and -2 < CASES[3][1] - CASES[3][2] < 0 and CASES[3][1] + CASES[3][2] < 2


@figure("f3-08-problem-read-ranges", size=(WIDE, 1.75), aspect="auto", kind="graph",
        alt="Four ranges on an axis from minus 6 to 10 milligrams per litre, with a grey zone from minus 2 to 2. Range a goes from "
            "minus 6 to 9, b from 3 to 7, c from 0.3 to 1.7, and d from minus 0.8 to 1.2.")
def problem_read_ranges(c):
    f = ph.Frame(c, (-8.2, 11), (-0.6, 4.5))
    c.polygon([f(-2, 0), f(2, 0), f(2, 4.3), f(-2, 4.3)], fill="#E6E6E6", color="#E6E6E6", width=0.1)
    c.path([f(-6.5, 0), f(10, 0)], width=0.8)
    c.path([f(0, 0), f(0, 4.3)], width=0.6, color="muted", dash="dashed")
    for v in range(-6, 11, 2):
        c.tick(f(v, 0))
        c.text(f(v, 0), str(v).replace("-", "\u2212"), pos="below", gap=3)
    c.text(f(2, -1.15), "gap, mg/L", pos="center")
    for k, (name, g, h) in enumerate(CASES):
        y = 3.75 - 0.98 * k
        c.text(f(-7.6, y), name, pos="center")
        c.segment(f(g - h, y), f(g + h, y), color=GAP, width=1.6)
        for v in (g - h, g + h):
            c.segment(f(v, y - 0.2), f(v, y + 0.2), color=GAP, width=1.0)
        c.point(f(g, y), color=GAP, r=2.0)

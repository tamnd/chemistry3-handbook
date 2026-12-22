"""F3, Chapter 8, fig:two-sleep-differences. The ten differences with the range of their mean, and the range from two lists."""

from _f3_08 import GAP, LIST_RANGE, OTHER, PAIR_RANGE, SLEEP, mean

from chb.figlib import WIDE, figure
from chb.figlib import physics as ph

assert LIST_RANGE[0] < 0 < PAIR_RANGE[0]


@figure("f3-08-sleep-differences", size=(WIDE, 1.9), aspect="auto", kind="graph",
        alt="An axis from minus 1 to 5 hours with a line at zero. Ten dots from 0 to 4.6. Below them the range from ten pairs, 0.7 "
            "to 2.5, and the range from two lists, minus 0.2 to 3.4. Both have the middle 1.58.")
def sleep_differences(c):
    f = ph.Frame(c, (-1.1, 6.9), (0, 4.2))
    c.path([f(-1, 0), f(5, 0)], width=0.8)
    c.path([f(0, 0), f(0, 4.1)], width=0.6, color="muted", dash="dashed")
    for v in range(-1, 6):
        c.tick(f(v, 0))
        c.text(f(v, 0), str(v).replace("-", "\u2212"), pos="below", gap=3)
    c.text(f(2, -1.05), "drug 2 minus drug 1, h", pos="center")
    seen = {}
    for v in sorted(SLEEP):
        k = seen.get(v, 0)
        seen[v] = k + 1
        c.point(f(v, 3.2 + 0.32 * k), color=GAP, r=2.2)
    c.text(f(5.1, 3.2), "ten differences", pos="right", color=GAP)
    for y, (a, b), colour, words in ((2.1, PAIR_RANGE, GAP, "ten pairs"), (1.0, LIST_RANGE, OTHER, "two lists")):
        c.segment(f(a, y), f(b, y), color=colour, width=1.6)
        for v in (a, b):
            c.segment(f(v, y - 0.2), f(v, y + 0.2), color=colour, width=1.0)
        c.point(f(mean(SLEEP), y), color=colour, r=2.4)
        c.text(f(5.1, y), words, pos="right", color=colour)

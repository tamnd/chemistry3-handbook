"""F3, Chapter 5, fig:bud-better-scale-nothing. The total against the line of the scale."""

from _f3_05 import BUDGET, LATER, MEAN, READ, TOTAL, total

from chb.figlib import WIDE, figure
from chb.figlib import physics as ph

FLOOR = total({**BUDGET, "scale": 0}.values())
assert f"{FLOOR:.2f}" == "2.35"


@figure("f3-05-better-scale-nothing", size=(WIDE, 2.2), aspect="auto", kind="graph",
        alt="A curve of the total against the line of the scale, both in percent. It starts flat at 2.35 for a perfect scale, goes through "
            "2.62 at 1.15, where we are today, and rises more steeply beyond. A dashed line lies at 2.35.")
def better_scale_nothing(c):
    f = ph.Frame(c, (0, 3.2), (0, 4.2))
    f.axes("", "", xticks=(0, 1, 2, 3), yticks=(0, 1, 2, 3, 4), over=(0, 0))
    c.text(f(1.6, -0.95), r"line of the scale, in \%", pos="center")
    c.text(f(0, 4.45), r"total, in \%", pos="right", gap=0)
    c.segment(f(0, FLOOR), f(3.2, FLOOR), color=LATER, width=0.9, dash="dashed")
    c.text(f(3.2, 1.95), "floor of the other lines, 2.35", pos="left", gap=0, color=LATER)
    c.path([f(0.05 * k, total((FLOOR, 0.05 * k))) for k in range(65)], color=READ, width=1.6)
    for x, y, words, dy in ((BUDGET["scale"], TOTAL, "today, 2.62", 0.42), (BUDGET["scale"] / 10, total((FLOOR, BUDGET["scale"] / 10)), "", 0)):
        c.point(f(x, y), color=MEAN, r=3.0)
        if words:
            c.text(f(x, y + dy), words, pos="center", color=MEAN)
    c.text(f(0.12, 2.8), "10 times better", pos="right", gap=0, color=MEAN)

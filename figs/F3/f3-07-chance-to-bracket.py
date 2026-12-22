"""F3, Chapter 7, fig:rep-chance-to-bracket. The chance that the true middle lies between the smallest and the largest of N readings."""

from _f3_07 import GOOD, tint

from chb.figlib import WIDE, figure
from chb.figlib import physics as ph

SHARE = {n: 100 * (1 - 2 ** (1 - n)) for n in range(2, 9)}
assert [round(v, 1) for v in SHARE.values()] == [50.0, 75.0, 87.5, 93.8, 96.9, 98.4, 99.2]


@figure("f3-07-chance-to-bracket", size=(WIDE, 2.3), aspect="auto", kind="graph",
        alt="Seven bars for 2 to 8 readings: 50, 75, 87.5, 94, 97, 98 and 99 of 100 cases. Each bar cuts the distance to 100 in half.")
def chance_to_bracket(c):
    f = ph.Frame(c, (1.4, 8.6), (0, 110))
    f.axes("", "", xticks=list(SHARE), yticks=[0, 25, 50, 75, 100], over=(0.1, 0.1), grid=False)
    c.path([f(1.4, 100), f(8.6, 100)], color="muted", width=0.6, dash="dashed")
    for n, v in SHARE.items():
        c.polygon([f(n - 0.3, 0), f(n + 0.3, 0), f(n + 0.3, v), f(n - 0.3, v)], fill=tint(GOOD, 0.5), color=GOOD, width=0.8)
        c.text(f(n, v / 2), f"{v:.1f}" if n == 4 else f"{v:.0f}", pos="center", size="footnotesize")
    c.text(f(1.4, 122), "cases of 100", pos="right", gap=0)
    c.text(f(8.6, -24), "number of readings N", pos="left", gap=0)

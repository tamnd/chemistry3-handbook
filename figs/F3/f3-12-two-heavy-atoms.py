"""F3, Chapter 12, fig:awt-two-heavy-atoms. Delta of hydrogen against delta of oxygen: the means of the 391 places, the line through the
samples, and the water of a desert basin far off the line (refs/usgsranges2002.yaml, pages 5 and 41)."""

from _f3_12 import HEAVY, LIGHT, MEAN
from _f3_12_rivers import LINE, MEANS, OXYGEN

from chb.figlib import WIDE, figure
from chb.figlib import physics as ph

DESERT = (31.3, 129)
assert f"{LINE[0] * DESERT[0] + LINE[1]:.0f}" == "265"


@figure("f3-12-two-heavy-atoms", size=(WIDE, 3.2), aspect="auto", kind="graph",
        alt="Delta of hydrogen against delta of oxygen. The 391 rivers lie close to a straight line from minus 23 and minus 178 to "
            "0 and plus 9. A water from a desert basin at plus 31.3 and plus 129 lies far below the line, which is at plus 265 there.")
def two_heavy_atoms(c):
    f = ph.Frame(c, (-25, 40), (-200, 300))
    f.axes("", "", xticks=(-20, -10, 0, 10, 20, 30), yticks=(-200, -100, 0, 100, 200), over=(0, 0))
    c.text(f(-25, 322), "$\\delta$ of hydrogen in ‰", pos="right", gap=0)
    c.text(f(40, -262), "$\\delta$ of oxygen in ‰", pos="left", gap=0)
    for s, h in MEANS.items():
        c.point(f(OXYGEN[s], h), color=LIGHT, r=1.3)
    a, b = LINE
    c.path([f(-24, a * -24 + b), f(1, a + b)], color=MEAN, width=1.0)
    c.path([f(1, a + b), f(34, a * 34 + b)], color=MEAN, width=1.0, dash="dashed")
    c.point(f(*DESERT), color=HEAVY, r=3.2)
    c.text(f(31.3, 88), "desert basin", color=HEAVY)
    c.arrow(f(31.3, 250), f(31.3, 146), color=HEAVY, width=0.9)
    c.text(f(-13, -145), "391 rivers", pos="right", gap=0, color=LIGHT)
    c.text(f(8, 170), "slope 8.2", color=MEAN)

"""F3, Chapter 5, fig:bud-lab-ten-fills. The simulated run of the lab: ten fillings with water, five with salt water."""

from _f3_05 import AIR, CHANGING, JUG_SALT, JUG_WATER, LATER, MEAN, MEAN_SALT, MEAN_WATER, READ, SALT_TRUE, SPREAD, WATER

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

PERFECT = (500 * WATER[20] / AIR, 500 * SALT_TRUE / AIR)
assert [f"{p:.1f}" for p in PERFECT] == ["498.6", "516.5"]


@figure("f3-05-lab-ten-fills", size=(FULL * 0.95, 2.5), aspect="auto", kind="graph",
        alt="Mass in grams against the number of the filling. Ten points for water between 496 and 508 grams, five for salt water between 513 and "
            "522. Dashed lines at 498.6 and 516.5 grams. Beside each group a bar of 4.6 grams on each side of its mean.")
def lab_ten_fills(c):
    f = ph.Frame(c, (0, 18.6), (490, 528))
    f.axes("", "", xticks=(2, 4, 6, 8, 10, 12, 14, 16), yticks=(490, 500, 510, 520), over=(0, 0))
    c.text(f(8.5, 482.6), "filling")
    c.text(f(0, 530.3), "mass of the liquid, in g", pos="right", gap=0)
    for first, data, middle, perfect, colour, name in ((1, JUG_WATER, MEAN_WATER, PERFECT[0], READ, "water"),
                                                       (12, JUG_SALT, MEAN_SALT, PERFECT[1], MEAN, "salt water")):
        last = first + len(data) - 1
        c.segment(f(first - 0.6, perfect), f(last + 0.6, perfect), color=LATER, width=1.1, dash="dashed")
        for i, m in enumerate(data):
            c.point(f(first + i, m), color=colour, r=3.0)
        x, u = last + 0.95, 5 * CHANGING
        c.segment(f(x, middle - u), f(x, middle + u), color=SPREAD, width=1.6)
        for s in (-1, 1):
            c.segment(f(x - 0.12, middle + s * u), f(x + 0.12, middle + s * u), color=SPREAD, width=1.6)
        c.text(f((first + last) / 2, max(data) + 3.0), name, color=colour)

"""A1, Chapter 12, fig:elc-bends. All 23 points of boric acid after the sum."""

from _a1_12 import RIGHT, STRUT, TITRANT, W, borate, dot, gran, page, ring, ruler

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

ALL = [(v, 1e9 * y) for v, y in gran(borate())]
END, STEEP = ruler(ALL[-8:])
EARLY, TILT = ruler(ALL[:8])
assert f"{END:.2f}" == "50.04" and 34.5 <= EARLY < 35.5


@figure("a1-12-where-the-line-bends", size=(FULL, 2.8), aspect="auto", kind="graph",
        alt="Twenty-three points from 3.9 to 46.2 mL. The last eight, full dots, lie on a straight line that meets the axis at 50.0 mL. Drawn backwards, this line runs below the first points, open dots. "
            "A dashed line through the first eight meets the axis at 35 mL.")
def bends(c):
    page(c, FULL, 2.8)
    f = ph.Frame(c, (0, 58), (0, 46), box=(1.5, 1.1, W - 0.6, 6.1))
    f.axes("", "", xticks=range(0, 56, 5), yticks=range(0, 46, 10), grid=True)
    c.text((W - 0.6, 0.3), STRUT + "base added in mL", pos="left", gap=0)
    c.text((1.5, 6.65), STRUT + r"$V \cdot 10^{-\mathrm{pH}}$ in $10^{-9}$ mL", pos="right", gap=0)
    c.path(f.fn(lambda v: STEEP * (v - END), 0, END), color=RIGHT, width=1.7)
    c.path(f.fn(lambda v: TILT * (v - EARLY), 1, EARLY), color=TITRANT, width=1.2, dash="dashed")
    for k, (v, y) in enumerate(ALL):
        (dot if k >= 15 else ring)(c, *f(v, y), RIGHT if k >= 15 else "ink", 0.11)
    c.text(f(39, 13), STRUT + "the last eight: 50.0 mL", pos="above right", gap=0, color=RIGHT)
    c.text(f(26.5, 3.5), STRUT + "the first eight: 35 mL", pos="left", gap=0, color=TITRANT)
    c.text(f(16, 34), STRUT + "The first points lie above the line.", pos="right", gap=0)

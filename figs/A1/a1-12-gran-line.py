"""A1, Chapter 12, fig:elc-gran-line. The four points of the example after the sum, and a ruler."""

from _a1_12 import RIGHT, STRUT, TITRANT, W, dot, gran, page, ruler

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

POINTS = [(v, 1e6 * y) for v, y in gran([(12, 4.936), (14, 5.128), (16, 5.362), (18, 5.714)])]
END, STEEP = ruler(POINTS)
assert [f"{y:.1f}" for _, y in POINTS] == ["139.1", "104.3", "69.5", "34.8"] and f"{END:.2f}" == "20.00"


@figure("a1-12-gran-line", size=(FULL, 2.7), aspect="auto", kind="graph",
        alt="Four dots on a falling straight line: 139.1 at 12 mL, 104.3 at 14, 69.5 at 16 and 34.8 at 18. The line goes on as a dashed line and meets the axis at 20.00 mL.")
def line(c):
    page(c, FULL, 2.7)
    f = ph.Frame(c, (10, 22), (0, 180), box=(1.6, 1.1, W - 0.6, 5.7))
    f.axes("", "", xticks=range(10, 23, 2), yticks=range(0, 181, 30), grid=True)
    c.text((W - 0.6, 0.3), STRUT + "base added in mL", pos="left", gap=0)
    c.text((1.6, 6.25), STRUT + r"$V \cdot 10^{-\mathrm{pH}}$ in $10^{-6}$ mL", pos="right", gap=0)
    g = lambda v: STEEP * (v - END)
    c.path(f.fn(g, 11, 18), color=RIGHT, width=1.8)
    c.path(f.fn(g, 18, END), color=RIGHT, width=1.6, dash="dashed")
    for v, y in POINTS:
        dot(c, *f(v, y), RIGHT, 0.12)
        c.text(f(v, y), f"{y:.1f}", pos="above right", gap=4)
    c.circle(f(END, 0), 0.17, n=28, color=TITRANT, width=1.7)
    c.text(f(END, 0) + (0.1, 0.35), STRUT + "20.00 mL", pos="above right", gap=0, color=TITRANT)

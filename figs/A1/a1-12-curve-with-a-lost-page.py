"""A1, Chapter 12, fig:elc-lost-page. Seven points of a titration curve, and a page that is torn away."""

from _a1_12 import ANALYTE, STRUT, W, dot, math, page

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

END, PK = 20.0, 4.76
PH = lambda v: PK - math.log10((END - v) / v)
POINTS = [(v, PH(v)) for v in (3, 6, 9, 12, 14, 16, 18)]
assert [f"{p:.3f}" for _, p in POINTS[3:]] == ["4.936", "5.128", "5.362", "5.714"]


@figure("a1-12-curve-with-a-lost-page", size=(FULL, 2.7), aspect="auto", kind="graph",
        alt="Seven dots of a titration between 3 and 18 mL. The pH goes from 4.0 to 5.7 and bends upwards. From 18.5 mL on the page is torn away along a rough edge with a brown stain, and only a "
            "question mark stands there.")
def lost(c):
    page(c, FULL, 2.7)
    f = ph.Frame(c, (0, 18.8), (3, 11), box=(1.5, 1.1, 9.4, 6.0))
    f.axes("", "", xticks=range(0, 19, 2), yticks=range(3, 12, 2), grid=True)
    edge = [(18.9, 2.55), (18.7, 3.6), (19.3, 4.4), (18.8, 5.3), (19.5, 6.2), (19.0, 7.1), (19.6, 8.0), (19.1, 9.0), (19.7, 9.9), (19.3, 11.4)]
    rim = [f(*p) for p in edge]
    c.polygon([*rim, (W, rim[-1][1]), (W, rim[0][1])], fill="white", color=None)
    c.path(rim, color="#92703F", width=2.6)
    c.path([(x + 0.16, y) for x, y in rim], color="#D8C3A0", width=2.2)
    for v, p in POINTS:
        dot(c, *f(v, p), ANALYTE, 0.12)
    c.text((11.6, 3.7), r"\Huge ?", color="#92703F")
    c.text((1.5, 6.4), "pH", pos="right", gap=0)
    c.text((f(18, 0)[0], 0.3), STRUT + "base added in mL", pos="left", gap=0)

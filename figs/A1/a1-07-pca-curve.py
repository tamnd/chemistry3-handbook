"""A1, Chapter 7, fig:edt-pca-curve. The exact curve of pCa at pH 10, with the five points of the example."""

from _a1_07 import ANALYTE, EDGE, K10, STRUT, TITRANT, curve, dot, draw, graph, page, pm

from chb.figlib import FULL, figure

FIVE = ((6.25, "2.95"), (12.40, "4.79"), (12.50, "6.48"), (12.60, "8.16"), (25.0, "10.25"))
assert all(f"{pm(v, K10):.2f}" == w for v, w in FIVE)


@figure("a1-07-pca-curve", size=(FULL, 2.8), aspect="auto", kind="graph",
        alt="pCa against the volume of EDTA from 0 to 25 mL. The curve starts at 2.60, passes 2.95 at 6.25 mL, jumps from 4.79 over 6.48 to 8.16 between 12.40 and 12.60 mL, and comes to 10.25 at 25 mL.")
def pca(c):
    page(c, FULL, 2.8)
    f = graph(c, (0, 25), (2, 11), (1.2, 1.1, 12.2, 6.0), range(0, 26, 5), range(2, 12), x="volume of EDTA in mL", y="pCa")
    c.segment(f(12.5, 2), f(12.5, 11), color=EDGE, width=1.0, dash="dashed")
    draw(c, f, curve(K10), ANALYTE, 2.4)
    for v, w in FIVE:
        q = f(v, pm(v, K10))
        dot(c, q, TITRANT)
        up, left = v in (6.25, 25.0), v < 12.45
        c.text((q[0] + (0 if up else -0.25 if left else 0.25), q[1] + (0.38 if v < 7 else -0.42 if up else 0)), STRUT + w, pos="center" if up else "left" if left else "right",
               gap=0, color=TITRANT)
    c.text((f(6.0, 0)[0], f(0, 6.6)[1]), STRUT + "calcium is left over,", color="mutedtext")
    c.text((f(6.0, 0)[0], f(0, 5.7)[1]), STRUT + "and it decides", color="mutedtext")
    c.text((f(19.3, 0)[0], f(0, 6.6)[1]), STRUT + "EDTA is left over,", color="mutedtext")
    c.text((f(19.3, 0)[0], f(0, 5.7)[1]), STRUT + "and it decides", color="mutedtext")

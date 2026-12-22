"""F3, Chapter 12, fig:awt-flat-shape-of-carbon. The interval of carbon as a flat shape, with its middle and one standard
uncertainty on each side."""

from _f3_12 import MEAN, OTHER, ends, tint, value_and_u

from chb.figlib import WIDE, figure
from chb.figlib import physics as ph

A, B = ends("C")
MID, U = value_and_u("C")
assert (A, B) == (12.0096, 12.0116) and f"{MID:.4f}" == "12.0106" and 0.57 < 2 * U / (B - A) < 0.58


@figure("f3-12-flat-shape-of-carbon", size=(WIDE, 2.0), aspect="auto", kind="graph",
        alt="A flat box over the axis of the atomic weight of carbon from 12.0096 to 12.0116. A line stands in the middle, at "
            "12.0106. A darker band reaches 0.00058 to each side of it and covers 58 percent of the box.")
def flat_shape_of_carbon(c):
    f = ph.Frame(c, (12.0088, 12.0124), (0, 1.5))
    for a, b, k in ((A, B, 0.86), (MID - U, MID + U, 0.6)):
        c.polygon([f(a, 0), f(b, 0), f(b, 1), f(a, 1)], fill=tint(MEAN, k), color=None)
    c.path([f(12.0088, 0), f(A, 0), f(A, 1), f(B, 1), f(B, 0), f(12.0124, 0)], color=MEAN, width=1.4)
    c.path([f(12.0088, 0), f(12.0124, 0)], width=0.8)
    c.segment(f(MID, 0), f(MID, 1.0), color=MEAN, width=1.4)
    for t in (12.0096, 12.0106, 12.0116):
        c.tick(f(t, 0), (0, 1))
        c.label(f(t, 0), f"{t:.4f}", pos="below", size="footnotesize", gap=2.6, tick=True)
    c.arrow(f(MID, 1.17), f(MID + U, 1.17), color=OTHER, width=0.9)
    c.arrow(f(MID, 1.17), f(MID - U, 1.17), color=OTHER, width=0.9)
    c.text(f(MID, 1.36), "0.00058 to each side", color=OTHER)
    c.text(f(12.01172, 0.5), "atomic weight", pos="right", gap=0, size="footnotesize")
    c.text(f(12.01172, 0.3), "of carbon", pos="right", gap=0, size="footnotesize")

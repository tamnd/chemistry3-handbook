"""O1, Chapter 7, fig:hil-lab-1935-line. ln k against 1000/T for the four points of Hughes and co-authors, with the line of least squares."""

import math

from _o1_07 import HILL, R, WARM, ZERO, page, tint

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

DATA = ((10.0, 0.152e-3), (19.85, 0.454e-3), (29.85, 1.26e-3), (39.80, 3.21e-3))       # data/O1/hughes-1935
XS = [1000 / (t + ZERO) for t, _ in DATA]
YS = [math.log(k) for _, k in DATA]
MX, MY = sum(XS) / 4, sum(YS) / 4
SLOPE = sum((x - MX) * (y - MY) for x, y in zip(XS, YS, strict=True)) / sum((x - MX) ** 2 for x in XS)
assert f"{-SLOPE * R * 1000:.1f}" == "75.4"
assert [f"{x:.3f}" for x in XS] == ["3.532", "3.413", "3.300", "3.195"] and [f"{y:.3f}" for y in YS] == ["-8.792", "-7.697", "-6.677", "-5.741"]


@figure("o1-07-lab-1935-line", size=(FULL, 3.0), kind="graph",
        alt="The logarithm of k against 1000 divided by T. Four points from 3.195 and minus 5.74 to 3.532 and minus 8.79 lie on a falling line, with the temperature beside each point. "
            "The slope gives 75.4 kilojoule per mole.")
def line(c):
    page(c, FULL, 3.0)
    f = ph.Frame(c, (3.15, 3.6), (-9.5, -5.0), box=(1.3, 1.15, 12.9, 6.9))
    for v in range(-9, -4):
        c.segment(f(3.15, v), f(3.6, v), color="light", width=0.5)
        c.label(f(3.15, v), str(v), pos="left", gap=3, size="footnotesize", tick=True)
    for n in range(4):
        x = 3.2 + 0.1 * n
        c.segment(f(x, -9.5), f(x, -5), color="light", width=0.5)
        c.label(f(x, -9.5), f"{x:.1f}", pos="below", gap=3, size="footnotesize", tick=True)
    c.segment(f(3.15, -9.5), f(3.6, -9.5), color="ink", width=0.6)
    c.segment(f(3.15, -9.5), f(3.15, -5), color="ink", width=0.6)
    c.path([f(x, MY + SLOPE * (x - MX)) for x in (3.17, 3.57)], color=HILL, width=1.5)
    for (t, _), x, y in zip(DATA, XS, YS, strict=True):
        c.circle(f(x, y), 0.1, color=WARM, width=1.0, fill=tint(WARM, 0.4))
        c.text(f(x, y), f"{t:g} °C", pos="above right", gap=5)
    c.text(f(3.2, -8.3), "slope: 75.4 kJ/mol", pos="right", gap=0, color=HILL)
    c.label((0.2, 7.3), r"\ln k", pos="right", gap=0)
    c.label((7.1, 0.35), r"1000/T\ \text{(1/K)}", pos="center")

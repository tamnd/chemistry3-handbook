"""F3, Chapter 4, fig:tru-correct-or-carry. Three reports of the oil on the balance."""

from _f3_04 import MEAN, READ

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

MASS = 50.000 * (1 - 1.2 / 8000) / (1 - 1.2 / 910)
assert abs(MASS - 50.0585) < 0.0001
REPORTS = (("as displayed", "50.000 ± 0.001 g", 50.000, 0.001), ("bias carried", "50.00 ± 0.06 g", 50.000, 0.060),
           ("bias corrected", "50.059 ± 0.001 g", 50.0585, 0.0014))


@figure("f3-04-correct-or-carry", size=(FULL * 0.9, 1.75), aspect="auto", kind="graph",
        alt="Three reports on an axis from 49.92 to 50.08 grams with a dashed line at 50.059. The report as displayed is a short bar "
            "at 50.000, far from the line. The second has a long bar from 49.94 to 50.06 that just reaches the line. The third is a "
            "short bar on the line.")
def correct_or_carry(c):
    f = ph.Frame(c, (49.86, 50.155), (0, 3))
    c.segment(f(49.93, 0), f(50.08, 0), width=0.6)
    for v in (49.94, 49.98, 50.02, 50.06):
        c.segment(f(v, 0), f(v, -0.09), width=0.6)
        c.text(f(v, -0.32), f"{v:.2f}", size="footnotesize", pos="center")
    c.text(f(50.005, -0.72), "mass of the oil, in g", pos="center")
    c.segment(f(MASS, 0), f(MASS, 3), color=MEAN, width=1.0, dash="dashed")
    for i, (name, words, v, u) in enumerate(REPORTS):
        y = 2.55 - 0.9 * i
        c.text(f(49.93, y), name, pos="left", gap=0)
        c.segment(f(v - u, y), f(v + u, y), color=READ, width=1.6)
        c.point(f(v, y), color=READ, r=2.6)
        c.text(f(50.08, y), words, pos="right", gap=0)

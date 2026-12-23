"""A1, Chapter 11, fig:cal-check-plans. Three plans with six readings and the place of the sample."""

from collections import Counter

from _a1_11 import ANALYTE, STRUT, page

from chb.figlib import FULL, figure

PLANS = (("A", (0, 2, 4, 6, 8, 10)), ("B", (0, 0, 0, 10, 10, 10)), ("C", (0, 0.5, 1, 1.5, 2, 2.5)))


@figure("a1-11-check-plan-the-points", size=(FULL, 1.9), aspect="auto", kind="graph",
        alt="Three number lines from 0 to 10 milligrams per litre. Plan A has points at 0, 2, 4, 6, 8 and 10. Plan B has three points at 0 and three at 10. Plan C has six points between 0 and 2.5. A grey bar "
            "at 6 shows where the sample is expected.")
def plans(c):
    page(c, FULL, 1.9)
    x = lambda v: 1.6 + 1.1 * v
    c.polygon([(x(5.6), 0.75), (x(6.4), 0.75), (x(6.4), 4.35), (x(5.6), 4.35)], fill="#E5E7EB", color=None)
    c.text((x(6), 4.58), STRUT + "sample", color="mutedtext")
    for k, (name, points) in enumerate(PLANS):
        y = 3.4 - 1.12 * k
        c.text((0.5, y + 0.15), STRUT + r"\textbf{" + name + "}")
        c.segment((x(0) - 0.2, y), (x(10) + 0.35, y), color="ink", width=1.0)
        for v in range(0, 11, 2):
            c.segment((x(v), y - 0.08), (x(v), y + 0.08), color="ink", width=0.8)
        for v, n in Counter(points).items():
            for j in range(n):
                c.circle((x(v), y + 0.17 + 0.29 * j), 0.12, n=20, fill=ANALYTE, color="white", width=0.6)
    for v in range(0, 11, 2):
        c.text((x(v), 0.75), str(v))
    c.text((x(10) + 0.4, 0.25), STRUT + "mg/L", pos="left", color="mutedtext")

"""A1, Chapter 11, fig:cal-check-report. Four readings on a scale with the limit and the mark for numbers."""

from _a1_11 import ANALYTE, STRUT, TITRANT, page

from chb.figlib import FULL, figure

FOUR = (("A", 0.03), ("B", 0.12), ("C", 0.90), ("D", 0.07))
LOW, HIGH, U = 0.08, 0.24, 0.08 / 3


@figure("a1-11-check-report-it", size=(FULL, 1.75), aspect="auto", kind="graph",
        alt="A scale from 0 to 1.0 milligrams per litre with upright lines at 0.08 and 0.24. Four readings with bars: A at 0.03, B at 0.12, C at 0.90 and D at 0.07.")
def four(c):
    page(c, FULL, 1.75)
    x = lambda v: 1.2 + 11.6 * v
    c.arrow((x(0), 0.95), (13.35, 0.95), color="ink", width=1.1)
    for k in range(0, 11, 2):
        c.segment((x(k / 10), 0.85), (x(k / 10), 1.05), color="ink", width=1.0)
        c.text((x(k / 10), 0.55), f"{k / 10:.1f}" if k else "0")
    c.text((x(0.5), 0.1), STRUT + "mg/L", color="mutedtext")
    for v, t in ((LOW, "0.08"), (HIGH, "0.24")):
        c.segment((x(v), 0.95), (x(v), 3.95), color=TITRANT, width=1.4, dash="dashed")
        c.text((x(v), 4.2), t, color=TITRANT)
    for k, (name, v) in enumerate(FOUR):
        y = 3.55 - 0.7 * k
        c.text((0.5, y), STRUT + r"\textbf{" + name + "}")
        c.segment((x(v - U), y), (x(v + U), y), color=ANALYTE, width=1.6)
        c.circle((x(v), y), 0.1, n=20, fill=ANALYTE, color=ANALYTE)
        c.text((x(v + U) + (0.15 if v != 0.03 else 0.45), y), f"{v:.2f}", pos="right", color=ANALYTE)

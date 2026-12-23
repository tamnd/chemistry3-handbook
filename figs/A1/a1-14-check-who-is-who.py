"""A1, Chapter 14, fig:qua-check-who. Three laboratories with four known samples each, for the check. The numbers are invented."""

from _a1_14 import ANALYTE, page, words

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

THERE = (15, 35, 55, 75)
LABS = {"A": tuple(1.3 * t for t in THERE), "B": (26, 21, 71, 62), "C": tuple(t + 14 for t in THERE)}


@figure("a1-14-check-who-is-who", size=(FULL, 2.15), aspect="auto", kind="graph",
        alt="Three squares with a diagonal and four points each. A: the points are near the diagonal at the small end and further and further above it at the large end. B: the points are above, below, above and below the diagonal. C: all four "
            "points are above the diagonal by the same height.")
def who(c):
    page(c, FULL, 2.15)
    for k, (name, found) in enumerate(LABS.items()):
        x = 0.75 + 4.45 * k
        f = ph.Frame(c, (0, 105), (0, 105), box=(x, 0.95, x + 3.8, 4.75))
        f.axes("", "", "", "", xticks=(), yticks=(), over=0.05)
        c.segment(f(0, 0), f(103, 103), color="muted", width=1.0, dash="dashed")
        for t, v in zip(THERE, found, strict=True):
            c.circle(f(t, v), 0.12, n=22, fill=ANALYTE, color=None)
        words(c, (x + 1.9, 5.1), r"\textbf{" + name + "}")
        words(c, (x + 1.9, 0.5), "what is there", colour="mutedtext")
        words(c, (x + 0.12, 4.45), "what is found", pos="right", colour="mutedtext")

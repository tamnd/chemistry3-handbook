"""A1, Chapter 14, fig:qua-errors. A shifted, a tilted and a scattered laboratory against the diagonal. The numbers are invented."""

from _a1_14 import ANALYTE, WRONG, page, words

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

THERE = (10, 25, 40, 55, 70, 85)
PLOTS = (("shifted", "always 12 more", lambda x, k: x + 12), ("tilted", "always 1.3 times as much", lambda x, k: 1.3 * x - 0), ("scattered", "no pattern", lambda x, k: x + (9, -14, 13, 11, -16, -3)[k]))
assert sum((9, -14, 13, 11, -16, -3)) == 0


@figure("a1-14-shifted-tilted-scattered", size=(FULL, 2.3), aspect="auto", kind="graph",
        alt="Three squares, each with what was found against what is there and a diagonal. Shifted: all points lie on a line above the diagonal and parallel to it. Tilted: the points lie on a line that starts at zero with the diagonal "
            "and goes away from it. Scattered: the points lie above and below the diagonal without a pattern.")
def errors(c):
    page(c, FULL, 2.3)
    for k, (name, why, found) in enumerate(PLOTS):
        x = 0.75 + 4.45 * k
        f = ph.Frame(c, (0, 118), (0, 118), box=(x, 0.95, x + 3.8, 4.75))
        f.axes("", "", "", "", xticks=(), yticks=(), over=0.05)
        c.segment(f(0, 0), f(116, 116), color="muted", width=1.0, dash="dashed")
        at = [f(t, found(t, j)) for j, t in enumerate(THERE)]
        if k < 2:
            c.segment(f(0, found(0, 0)), f(88, found(88, 0)), color=WRONG, width=1.6)
        for j, (t, p) in enumerate(zip(THERE, at, strict=True)):
            c.segment(f(t, t), p, color=WRONG, width=0.8)
            c.circle(p, 0.1, n=20, fill=ANALYTE, color=None)
        words(c, (x + 1.9, 5.45), r"\textbf{" + name + "}")
        words(c, (x + 1.9, 5.02), why, colour="mutedtext")
        words(c, (x + 1.9, 0.55), "what is there", colour="mutedtext")
        words(c, (x + 0.12, 4.45), "what is found", pos="right", colour="mutedtext")

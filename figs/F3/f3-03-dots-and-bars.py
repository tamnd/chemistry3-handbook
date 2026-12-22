"""F3, Chapter 3, fig:sca-dots-and-bars. The same 100 results as dots and as bars."""

from _f3_03 import COUNTS, READ, bars, percent

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

TICKS = [62, 64, 66, 68, 70, 72, 74, 76, 78, 80, 82]


@figure("f3-03-dots-and-bars", size=(FULL, 3.5), kind="graph",
        alt="Two pictures of the same 100 results. On top each result is one dot, and equal results stand on each "
            "other. Below, each pile of dots is a bar with its count over it: 1 at 0.062, then 5, 6, 9, 13, three times "
            "15 at 0.067 to 0.069, then 7, 6, 2, 3, none, 1 and 1 at 0.076, and a single one at 0.082.")
def dots_and_bars(c):
    g = ph.Frame(c, (61, 83), (0, 15), box=(0, 4.2, 11.6, 7.2))
    c.segment(g(61, 0), g(83, 0), color="ink", width=0.5)
    for v, n in COUNTS.items():
        for j in range(n):
            c.point(g(v, j + 0.5), color=READ, r=1.9)
    c.text(g(73.5, 13), "(a) one dot for each result", pos="right", gap=0)
    f = ph.Frame(c, (61, 83), (0, 16), box=(0, 0, 11.6, 3.2))
    c.segment(f(61, 0), f(83, 0), color="ink", width=0.5)
    for t in TICKS:
        c.tick(f(t, 0))
        c.label(f(t, 0), percent(t), pos="below", size="footnotesize", tick=True)
    c.text(f(72, -2.4), "magnesium found, in percent")
    bars(f, COUNTS)
    for v, n in COUNTS.items():
        c.label(f(v, n), str(n), pos="above", size="footnotesize", gap=1.5, tick=True)
    c.text(f(73.5, 13), "(b) one bar for each value", pos="right", gap=0)

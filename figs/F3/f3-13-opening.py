"""F3, Chapter 13, fig:con-opening. Fifteen distances to the Sun with their limits, and the length that is fixed today."""

from _f3_13 import AU, DOUBT, FIXED, HOLDS, READ, SUN

from chb.figlib import BACK, FULL, figure
from chb.figlib import physics as ph


@figure("f3-13-opening", size=(FULL, 3.0), aspect="auto", kind="graph",
        alt="Fifteen points in the order of their years, from 1895 to 1961, each with a bar for its limits. They go up and down "
            "between 92.8 and 93.3 million miles. No point lies inside the bar before it. A horizontal line marks the length that is "
            "fixed today, 92.956. Only the bars of number 8, of 1950, and number 14, of 1961, touch the line.")
def opening(c):
    f = ph.Frame(c, (0.2, 15.8), (92.7, 93.45))
    c.path([f(0.2, 93.42), f(0.2, 92.7), f(15.8, 92.7)], width=0.5)
    for y in (92.8, 92.9, 93.0, 93.1, 93.2, 93.3, 93.4):
        c.path([f(0.2, y), f(15.8, y)], color="light", width=0.4, layer=BACK)
        c.label(f(0.2, y), f"{y:.1f}", pos="left", size="footnotesize", tick=True)
    c.text(f(0.2, 93.46), "million miles", pos="right", gap=0)
    c.path([f(0.2, AU), f(15.8, AU)], color=FIXED, width=1.1)
    c.text(f(15.8, 93.115), "fixed today:", pos="left", gap=0, color=FIXED)
    c.text(f(15.8, 93.065), "92.9558", pos="left", gap=0, color=FIXED)
    for i, ((_, year, v, low, high), ok) in enumerate(zip(SUN, HOLDS, strict=True), 1):
        colour = DOUBT if ok else READ
        c.segment(f(i, low), f(i, high), color=colour, width=1.7)
        for e in (low, high):
            c.segment(f(i - 0.16, e), f(i + 0.16, e), color=colour, width=0.9)
        c.point(f(i, v), color=colour, r=2.1)
        c.text(f(i, 92.665), str(year), pos="center", size="scriptsize")

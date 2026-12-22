"""F3, Chapter 3, fig:sca-means-of-four. The 100 results and the means of 25 groups of four on one scale."""

from _f3_03 import FOURS, MEAN, READ, RESULTS, SPREAD, M, S, deviation, percent

from chb.figlib import WIDE, figure
from chb.figlib import physics as ph


def dots(f, values, colour, r):
    piled = {}
    for v in sorted(values):
        n = piled[v] = piled.get(v, 0) + 1
        f.c.point(f(v, n - 0.4), color=colour, r=r)


@figure("f3-03-means-of-four", size=(WIDE, 3.2), aspect="auto", kind="graph",
        alt="Two dot plots with the same scale from 0.062 to 0.082 percent. The 100 single results spread over all of it. "
            "The 25 means of four lie between 0.0658 and 0.0700 percent. Bars under the dots show the standard "
            "deviations, 0.0030 and 0.0013 percent.")
def means_of_four(c):
    ticks = [62, 66, 70, 74, 78, 82]
    top = ph.Frame(c, (61, 83.5), (0, 16), box=(0, 3.6, 10, 7.0))
    low = ph.Frame(c, (61, 83.5), (0, 8), box=(0, 0, 10, 1.9))
    for f, values, colour, words, r in ((top, RESULTS, READ, "100 single results", 1.6),
                                        (low, FOURS, MEAN, "25 means of four", 1.8)):
        f.axes("", "", xticks=ticks, xticklabels=[percent(t) for t in ticks] if f is low else [""] * len(ticks),
               yticks=[], grid=False, over=(0.2, 0.0), yat=None)
        dots(f, values, colour, r)
        m, s = M, deviation(values)
        y = 13.5 if f is top else 6.6
        x0 = f(75, y)
        c.text(x0, words, pos="right", gap=0, color=colour)
        drop = 0.42
        a, b = f(75, y) + (0, -drop), f(75 + s, y) + (0, -drop)
        c.segment(tuple(a), tuple(b), color=SPREAD, width=2.0)
        c.label((b[0] + 0.12, b[1]), f"s = {s / 1000:.4f}" + r"\,\%", pos="right", gap=0, color=SPREAD)
        c.path([f(m, 0), f(m, 15.8 if f is top else 7.4)], color="muted", width=0.6, dash="dashed")
    c.text((10, -0.95), "magnesium found, in percent", pos="left", gap=0)
    assert abs(S - 3.036) < 0.001 and min(FOURS) == 65.75 and max(FOURS) == 70

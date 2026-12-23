"""P4, Chapter 2, fig:fad-lab-example-heights. The invented first run in the views h, root of h, ln h, with a line and its rest."""

import math

from _p4_02 import BACK, FULL, HIDDEN, MARKS, RUN1, USED, frame, np, page, rings

from chb.figlib import figure

VIEWS = (("h", "cm", lambda h: h, BACK, 7), ("\\sqrt{h}", "", math.sqrt, HIDDEN, 2), ("\\ln h", "", math.log, USED, 4))


@figure("p4-02-lab-example-heights", size=(FULL, 2.75), kind="graph",
        alt="Three graphs of thirteen rings against the time from 0 to 849 seconds, each with a straight line. The height bends upwards from its line, the "
            "logarithm bends downwards, and the root lies almost on its line. Three narrow graphs below show the rest in percent of the range: up to 7 for "
            "the height, 2 for the root and 4 for the logarithm, each with a pattern.")
def heights(c):
    page(c, FULL, 2.75)
    t = np.array(RUN1, float)
    for i, (name, unit, view, col, most) in enumerate(VIEWS):
        x0 = 1.0 + 4.45 * i
        ys = np.array([view(h) for h in MARKS])
        b, a = np.polyfit(t, ys, 1)
        lo, hi = float(ys.min()), float(ys.max())
        rest = 100 * (ys - a - b * t) / (hi - lo)
        assert round(max(abs(rest))) == most
        yt = [view(h) for h in (4, 8, 16)]
        f = frame(c, (0, 900), (lo - 0.08 * (hi - lo), hi + 0.05 * (hi - lo)), (x0, 3.1, x0 + 3.25, 6.0))
        f.axes("", name, "", unit, xticks=(0, 300, 600, 900), xticklabels=["", "", "", ""], yticks=yt,
               yticklabels=["4", "8", "16"] if i == 0 else [f"{v:.2f}".rstrip("0").rstrip(".") for v in yt], over=0.2)
        c.segment(f(0, a), f(860, a + 860 * b), color="muted", width=1.0)
        rings(c, f, t, ys, color=col)
        g = frame(c, (0, 900), (-8, 8), (x0, 0.85, x0 + 3.25, 2.35))
        g.axes("t" if i == 2 else "", "\\text{rest}" if i == 0 else "", "s" if i == 2 else "", "\\%" if i == 0 else "", xticks=(0, 300, 600, 900),
               yticks=(-5, 0, 5), yticklabels=["\u22125", "0", "5"], over=0.15)
        c.segment(g(0, 0), g(900, 0), color="muted", width=0.8)
        rings(c, g, t, rest, color=col, r=1.4)

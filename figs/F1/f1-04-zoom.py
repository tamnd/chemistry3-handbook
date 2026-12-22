"""F1, Chapter 4, fig:slo-zoom. The curve of the gas under a magnifying glass: from near, it is a straight line."""

from _f1_04 import AIR, NRT, OTHER

from chb.figlib import FULL, figure, tint
from chb.figlib import physics as ph

ROOM = (0.5, 0.05, 0.005)                              # bar, on each side of 1 bar


@figure("f1-04-zoom", size=(FULL, 2.3), kind="graph",
        alt="Three graphs of the volume of a gas against its pressure around 1 bar, with the line that touches the curve at 1 "
            "bar. In the first, from 0.5 to 1.5 bar, the curve bends away from the line. In the second, ten times "
            "enlarged, it nearly lies on it. In the third, a hundred times enlarged, one line covers the other.")
def zoom(c):
    for i, (r, words) in enumerate(zip(ROOM, ("(a)", "(b) 10 times", "(c) 100 times"), strict=True)):
        x0 = 7.4 * i
        f = ph.Frame(c, (1 - r, 1 + r), (NRT * (1 - 1.1 * r), NRT * (1 + 1.1 * r)), box=(x0, 0, x0 + 5.6, 5.6))
        c.path([(x0, 0), (x0 + 5.6, 0), (x0 + 5.6, 5.6), (x0, 5.6)], closed=True, color="ink", width=0.7)
        lo = max(1 - r, 1 / (1 + 1.1 * r))
        c.curve(f.fn(lambda p: NRT / p, lo, 1 + r), color=AIR, width=2.6)
        c.segment(f(1 - r, NRT * (1 + r)), f(1 + r, NRT * (1 - r)), color=OTHER, width=0.9)
        c.point(f(1, NRT), color="ink", r=2.2)
        if i < 2:
            q, w = f(1, NRT), 0.28
            c.path([q + (-w, -w), q + (w, -w), q + (w, w), q + (-w, w)], closed=True, color="muted", width=0.6)
        for p in (1 - r, 1, 1 + r):
            c.label(f(p, f.yr[0]), f"{p:g}", pos="below", size="footnotesize", gap=3)
        c.text((x0 + 5.4, 5.05), words, pos="left", gap=0)
    c.label((21.4, -0.35), r"p\;(\mathrm{bar})", pos="right", gap=0)

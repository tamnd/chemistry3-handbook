"""F3, Chapter 8, fig:two-map-of-p. Lines of equal chance over the degrees of freedom."""

from _f3_08 import EMPTY_T, GAP, OTHER, limit_of_t

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

LINES = [(0.10, "0.10"), (0.05, "0.05"), (0.01, "0.01"), (0.002, "0.002")]
assert sum(t > limit_of_t(0.05, 8) for t in EMPTY_T) == 1
TOP = 9.0


@figure("f3-08-map-of-p", size=(FULL, 2.6), aspect="auto", kind="graph",
        alt="Four curves of the ratio t over the degrees of freedom from 1 to 20, for the chances 0.10, 0.05, 0.01 and 0.002. All "
            "fall steeply up to about 5 and then flatten. Ten dots stand above 8 on the axis, one of them just above the curve "
            "for 0.05. An arrow at 7 points up to the globe, which has t = 22.")
def map_of_p(c):
    f = ph.Frame(c, (-1.0, 23.0), (0, TOP))
    for p, words in LINES:
        pts = []
        for k in range(10, 201):
            t = limit_of_t(p, k / 10)
            if t <= TOP:
                pts.append(f(k / 10, t))
        c.path(pts, color=GAP, width=1.2)
        c.text(f(20, limit_of_t(p, 20) + {0.10: -0.2, 0.05: 0.12}.get(p, 0)), words, pos="right", color=GAP)
    c.path([f(0, TOP), f(0, 0), f(20.3, 0)], width=0.8)
    for nu in range(2, 21, 2):
        c.tick(f(nu, 0))
        c.text(f(nu, 0), str(nu), pos="below", gap=3)
    for t in range(0, 9, 2):
        c.path([f(-0.15, t), f(0, t)], width=0.7)
        c.text(f(-0.15, t), str(t), pos="left", gap=2)
    c.text(f(0.3, 8.7), "$t$", pos="right", gap=0)
    c.text(f(10, -1.55), "degrees of freedom", pos="center")
    c.text(f(21.2, 4.6), "$P$", pos="center", color=GAP)
    for t in EMPTY_T:
        c.point(f(8, t), color=OTHER, r=1.8)
    c.text(f(8.3, 0.75), "the ten empty gaps", pos="right", gap=0, color=OTHER)
    c.arrow(f(7, 7.0), f(7, 8.8), color=OTHER, width=1.2)
    c.text(f(7.3, 8.0), "the globe, at 22", pos="right", gap=0, color=OTHER)

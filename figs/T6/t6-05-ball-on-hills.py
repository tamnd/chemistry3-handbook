"""T6, Chapter 5, fig:hys-ball-on-hills. The same three states as two valleys and a ridge: the area between the line and the S, added up."""

from _t6 import BACK, GREY, LINE, MADE, MARK, REMOVED, page, says, simpson, tint, words
from _t6_05 import COLD, HOT, RIDGE, made

from chb.figlib import FULL, figure

def land(t):
    return simpson(lambda s: s - 300 - made(s), COLD, t, 200)


DEPTH = land(RIDGE), land(HOT)
assert 300 < DEPTH[0] < 700 and DEPTH[1] < -700


@figure("t6-05-ball-on-hills", size=(FULL, 2.9), kind="graph",
        alt="A landscape with a shallow blue valley at 301 kelvins, a low ridge at 343 kelvins and a deep red valley at 419 "
            "kelvins. A ball lies in each valley, and a third one lies on the ridge with small arrows to both sides.")
def views(c):
    page(c, FULL, 2.9)
    lo, hi = land(HOT), max(land(285), land(RIDGE))
    def at(t, h):
        return 0.9 + (t - 285) * 11.6 / 155, 1.9 + (h - lo) * 3.6 / (hi - lo)
    pts = [at(285 + 155 * i / 200, land(285 + 155 * i / 200)) for i in range(201)]
    cut = min(range(201), key=lambda i: abs(285 + 155 * i / 200 - RIDGE))
    c.path([(pts[0][0], 1.4), *pts[:cut + 1], (pts[cut][0], 1.4)], closed=True, color=None, width=0, fill=tint(REMOVED, 0.8), layer=BACK)
    c.path([(pts[cut][0], 1.4), *pts[cut:], (pts[-1][0], 1.4)], closed=True, color=None, width=0, fill=tint(MADE, 0.8), layer=BACK)
    c.path(pts, color="ink", width=2.0)
    for t, ink in ((COLD, REMOVED), (RIDGE, GREY), (HOT, MADE)):
        p = at(t, land(t))
        c.circle((p[0], p[1] + 0.28), 0.25, fill=ink, color=LINE, width=0.8, layer=MARK)
        words(c, p[0], 1.05, f"{t:.0f} K")
    p = at(RIDGE, land(RIDGE))
    c.arrow((p[0] - 0.35, p[1] + 0.35), (p[0] - 1.0, p[1] + 0.2), color=GREY, width=1.3)
    c.arrow((p[0] + 0.35, p[1] + 0.35), (p[0] + 1.0, p[1] + 0.2), color=GREY, width=1.3)
    words(c, p[0], p[1] + 0.95, ["lies still,", "but not for long"], colour=GREY)
    q = at(HOT, land(HOT))
    words(c, q[0], q[1] + 0.95, "comes back", colour=MADE)
    q = at(COLD, land(COLD))
    words(c, q[0], q[1] + 1.05, "comes back", colour=REMOVED)
    says(c, 13.2, 0.35, "computed from the two curves")

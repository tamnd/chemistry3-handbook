"""E1, Chapter 12, fig:pil-people. One amount in twenty invented people: the half-life, the speed of entry and the size of the body differ."""

import numpy as np
from _e1 import page
from _e1_12 import ACTIVE, hashed, one_tablet

from chb.figlib import WIDE, figure
from chb.figlib import physics as ph

PEOPLE = [(2.5 * 2.4 ** hashed(k, 31), 0.45 * 4 ** hashed(k, 32), 0.7 * 2 ** hashed(k, 33)) for k in range(20)]
XS = np.linspace(0, 16, 160)
ALL = [[one_tablet(x, *p) for x in XS] for p in PEOPLE]
TOPS = [max(y) for y in ALL]
MIDDLE = [one_tablet(x, 2.5 * 2.4 ** 0.5, 0.9, 0.7 * 2 ** 0.5) for x in XS]        # the middle value of each of the three
assert min(TOPS) < max(MIDDLE) < max(TOPS)
assert len(ALL) == 20 and max(TOPS) / min(TOPS) > 2


@figure("e1-12-people-differ", size=(WIDE, 2.4), kind="graph",
        alt="Twenty thin curves of the amount in the blood against the time from 0 to 16 hours. All climb and fall, but the highest top is more than twice as high as the lowest one, and the tops "
            "come at different times. A thick curve is the middle one.")
def people(c):
    page(c, WIDE, 2.4)
    w = WIDE * 2.54
    f = ph.Frame(c, (0, 16), (0, 1.15), box=(0.6, 0.95, w - 0.6, 5.1))
    f.axes("", "", "", "", xticks=range(0, 17, 4), yticks=(), over=(0.2, 0.15))
    for ys in ALL:
        c.path(f.pts(XS, ys), color="muted", width=0.6)
    c.path(f.pts(XS, MIDDLE), color=ACTIVE, width=2.2)
    i = int(np.argmin(abs(XS - 9.5)))
    c.segment(f(9.5, MIDDLE[i]), f(10.6, 0.75), color="ink", width=0.7)
    c.text(f(10.7, 0.75), "the middle of all", pos="right", gap=0, halo=True, color=ACTIVE)
    k, m = int(np.argmax(TOPS)), int(np.argmin(TOPS))
    for j, t, dx, dy in ((k, "highest top", 1.6, 0.05),):
        q = (XS[int(np.argmax(ALL[j]))], TOPS[j])
        c.segment(f(*q), f(q[0] + dx, q[1] + dy), color="ink", width=0.7)
        c.text(f(q[0] + dx + 0.1, q[1] + dy), t, pos="right", gap=0, halo=True)
    c.point(f(XS[int(np.argmax(ALL[m]))], TOPS[m]), color="ink", r=2.2)
    c.point(f(XS[int(np.argmax(ALL[k]))], TOPS[k]), color="ink", r=2.2)
    c.text((w - 0.4, 0.25), "hours after the tablet", pos="left", gap=0)
    c.text((0.8, 5.65), "amount in the blood", pos="right", gap=0)

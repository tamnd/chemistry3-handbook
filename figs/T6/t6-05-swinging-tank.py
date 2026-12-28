"""T6, Chapter 5, fig:hys-swinging-tank. A tank with a cooled wall that finds no rest: its road on the map and its temperature over the time."""

from _t6 import GREY, TANK, mark, page, plot, says
from _t6_05 import road, same, share, states

from chb.figlib import FULL, figure

REST = states(320, 2, 320, tau=200, rise=150)
assert len(REST) == 1
same(REST[0], 361.2, 1)
ROWS = road(REST[0] + 1, share(REST[0], 200), 4800, feed=320, w=2, wall=320, tau=200, rise=150, step=1)
LATE = [r for r in ROWS if r[0] > 3000]
same(min(r[1] for r in LATE), 350, 0)
same(max(r[1] for r in LATE), 379, 0)
UPS = [a[0] for a, b in zip(LATE, LATE[1:]) if a[1] < REST[0] <= b[1]]
assert abs((UPS[-1] - UPS[0]) / (len(UPS) - 1) - 476.5) < 2


@figure("t6-05-swinging-tank", size=(FULL, 2.9), kind="graph",
        alt="Left, a map of conversion against temperature: a road starts at a ring near the middle and winds outwards into a "
            "closed loop, which it follows for ever. A square in the middle marks the steady state at 361 kelvins. Right, the "
            "temperature over 60 minutes: it swings between 350 and 379 kelvins, with a sharp rise and a slow fall, once in eight "
            "minutes.")
def views(c):
    page(c, FULL, 2.9)
    at = plot(c, (1.3, 1.4, 5.6, 6.0), (345, 385), (0.65, 0.97), (350, 360, 370, 380), (0.7, 0.8, 0.9), "temperature, K", "conversion")
    c.path([at(a, b) for s, a, b in ROWS[::4] if s < 3700], color=TANK, width=0.8)
    c.path([at(a, b) for s, a, b in ROWS[::4] if s > 4200], color=TANK, width=2.4)
    mark(c, *at(REST[0], share(REST[0], 200)), "ink", r=0.11)
    u = plot(c, (7.4, 1.4, 12.9, 6.0), (0, 60), (345, 385), (0, 10, 20, 30, 40, 50, 60), (350, 360, 370, 380), "time, min", "temperature, K")
    c.segment(u(0, REST[0]), u(60, REST[0]), color=GREY, width=1.0, dash="dashed")
    c.path([u(s / 60, a) for s, a, _ in ROWS[::3] if s <= 3600], color=TANK, width=1.8)
    says(c, 13.2, 0.3, "computed")

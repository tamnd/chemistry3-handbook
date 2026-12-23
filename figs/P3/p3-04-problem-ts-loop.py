"""P3, Chapter 4, fig:one-problem-ts-loop. A round with two strokes at constant volume, in the plane of T and S."""

import math

from _p3_04 import COLD, CV, HEAT, R, WORK, page, ph, say

from chb.figlib import WIDE, figure

H = 2.7
UP, OUT = CV * math.log(450 / 300), R * math.log(2)
assert (round(UP, 2), round(OUT, 2)) == (8.43, 5.76)


@figure("p3-04-problem-ts-loop", size=(WIDE, H), kind="graph",
        alt="The plane of temperature and entropy. From A at 300 kelvin and zero a curve rises to B at 450 kelvin and 8.43 joules per kelvin. A level line goes to C at 14.19. A curve falls to D at 300 kelvin and 5.76, and a "
            "level line goes back to A.")
def loop(c):
    page(c, WIDE, H)
    f = ph.Frame(c, (0, 16.5), (240, 490), box=(1.0, 0.85, 9.3, 5.9))
    f.axes("S", "T", "J/K", "K", xticks=(0, OUT, UP, UP + OUT), xticklabels=("0", "5.76", "8.43", "14.19"), yticks=(300, 350, 400, 450), over=0.25, grid=False)
    rise = [(CV * math.log(t / 300), t) for t in range(300, 451, 3)]
    fall = [(s + OUT, t) for s, t in reversed(rise)]
    c.path([f(*p) for p in rise + fall], closed=True, color=None, fill="#EFF3FD")
    for pts, col in ((rise, HEAT), ([rise[-1], fall[0]], HEAT), (fall, COLD), ([fall[-1], rise[0]], COLD)):
        c.path([f(*p) for p in pts], color=col, width=1.8)
        if len(pts) > 2:
            c.arrow(f(*pts[24]), f(*pts[27]), color=col, width=1.8)
        else:
            m = [(p[0] * (1 - k) + q[0] * k, p[1]) for p, q in (pts,) for k in (0.45, 0.6)]
            c.arrow(f(*m[0]), f(*m[1]), color=col, width=1.8)
    for (s, t), name, pos in ((rise[0], "A", "below right"), (rise[-1], "B", "above"), (fall[0], "C", "above"), (fall[-1], "D", "below")):
        c.circle(f(s, t), 0.1, color=None, fill="ink")
        say(c, *f(s, t), name, pos=pos, gap=4)
    say(c, *f(7.1, 372), "work", WORK)

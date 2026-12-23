"""P3, Chapter 4, fig:one-the-lost-area. The work of the jump and the work of the slowest path."""

from _p3_04 import HIGH, LOW, RT, SLOW, WORK, area, page, ph, say

from chb.figlib import FULL, figure

H = 2.6
JUMP = 100 * (HIGH - LOW)
assert round(SLOW) == 1718 and abs(JUMP - 1240) < 1           # the text prints 1718 - 1240 = 478


@figure("p3-04-the-lost-area", size=(FULL, H), kind="graph",
        alt="Pressure against volume from 12.4 to 24.8 litres. A dark rectangle of the height 1 bar is the work of the jump, 1240 joules. Above it, up to the curve of "
            "the slow path, lies a light area of 478 joules.")
def lost(c):
    page(c, FULL, H)
    f = ph.Frame(c, (8, 30), (0, 2.2), box=(1.0, 0.85, 12.3, 5.5))
    f.axes("V", "p", "L", "bar", xticks=(12.4, 24.8), yticks=(0, 1, 2), over=0.25, grid=False)
    vs = [LOW + (HIGH - LOW) * k / 60 for k in range(61)]
    area(c, f, [(LOW, 0), (HIGH, 0), (HIGH, 1), (LOW, 1)], WORK, 0.5)
    area(c, f, [(LOW, 1), (HIGH, 1), *((v, RT / 100 / v) for v in reversed(vs))], WORK, 0.86)
    f.curve(lambda v: RT / 100 / v, 11.4, 29.5, color="ink")
    c.path([f(LOW, 2), f(LOW, 1), f(HIGH, 1)], color=WORK, width=1.6)
    for v, p, pos in ((LOW, 2, 45), (HIGH, 1, 45)):
        c.circle(f(v, p), 0.09, color=None, fill="ink")
    say(c, *f(18.6, 0.5), "won in the jump: 1240 J")
    say(c, *f(20.3, 1.85), "lost chance: 478 J", WORK, "right")
    c.segment(f(20.3, 1.83), f(16.2, 1.25), color=WORK, width=0.6)
    say(c, *f(11.9, 1.2), "", pos="left")

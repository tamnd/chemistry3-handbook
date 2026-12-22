"""F1, Chapter 4, fig:slo-wilhelmy-points. The readings of 1850, and the slope between each reading and the next."""

from _f1_04 import SLOPE, SUGAR, T, THIRD, TURN, steps

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

S = {(a, b): s for a, b, s in steps()}
assert [round(S[k], 3) for k in ((180, 210), (210, 240), (240, 270))] == [-0.108, -0.117, -0.108]


@figure("f1-04-wilhelmy-points", size=(FULL, 2.7), kind="graph",
        alt="Two graphs against the time in minutes. The first has twenty readings of the angle on a smooth falling row. The "
            "second has the size of the slope between neighbours as steps. It falls from 0.20 to 0.02 degrees per minute, "
            "but not evenly: it stays level for an hour, and between 210 and 240 minutes it goes up again.")
def wilhelmy_points(c):
    f = ph.Frame(c, (0, 660), (-15, 50), box=(0, 0, 8.4, 6.2))
    f.axes("t", r"\alpha", "min", r"{}^{\circ}", xticks=(0, 120, 240, 360, 480, 600), yticks=(-10, 0, 10, 20, 30, 40, 50), over=0.4)
    c.points(f.pts(T, TURN), color=SUGAR, r=1.9)
    g = ph.Frame(c, (0, 660), (0, 0.22), box=(12.0, 0, 20.4, 6.2))
    g.axes("t", "", "min", "", xticks=(0, 120, 240, 360, 480, 600), yticks=(0, 0.05, 0.10, 0.15, 0.20),
           yticklabels=("0", "0.05", "0.10", "0.15", "0.20"), over=0.4)
    last = None
    for a, b, s in steps():
        if last is not None:
            c.segment(g(a, last), g(a, -s), color=SLOPE, width=0.7)
        c.segment(g(a, -s), g(b, -s), color=THIRD if a == 210 else SLOPE, width=2.6 if a == 210 else 1.5)
        last = -s
    c.text(g(262, 0.142), "faster again?", pos="right", color=THIRD, gap=0)
    c.segment(g(258, 0.14), g(230, 0.121), color=THIRD, width=0.7)
    c.text((12.2, 6.95), "size of the slope (°/min)", pos="right", gap=0)

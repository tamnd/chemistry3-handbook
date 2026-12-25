"""P7, Chapter 8, fig:wal-signal-moves-on. The invented signal along a fibre at four moments."""

from _p7 import GREY, STRUT, page
from _p7_08 import signal

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

SPEED = 25                                        # m/s, that is 25 mm in each ms
LONG = 200                                        # mm
START = 1.4                                       # ms, so that the front is on the picture in the first strip


def along(x, t):
    return signal(START + t - x / SPEED)


def front(t):
    """The place in mm where the voltage passes zero in the front."""
    return max(0.1 * k for k in range(10 * LONG + 1) if along(0.1 * k, t) > 0)


assert [round(front(t + 1) - front(t)) for t in range(3)] == [SPEED] * 3


@figure("p7-08-signal-moves-on", size=(FULL, 3.4), kind="graph",
        alt="Four strips one above the other, at 0, 1, 2 and 3 milliseconds. Each shows the voltage along 200 millimetres of a fibre. In each a hump of the same "
            "shape stands 25 millimetres further to the right than in the strip above. An arrow shows the way of the signal.")
def moves(c):
    page(c, FULL, 3.4)
    c.arrow((2.2, 8.15), (4.6, 8.15), color="accent", width=1.8)
    c.text((4.7, 8.15), STRUT + "25 mm in each millisecond", pos="right", gap=1)
    for t in range(4):
        low = 6.25 - 1.6 * t
        f = ph.Frame(c, (0, LONG), (-80, 45), box=(2.2, low, 12.7, low + 1.35))
        xs = [0.5 * k for k in range(2 * LONG + 1)]
        c.segment(f(0, -60), f(LONG, -60), color=GREY, width=0.7, dash="dotted")
        f.curve((xs, [along(x, t) for x in xs]), color="accent", width=2.0)
        c.segment(f(0, -80), f(0, 45), width=0.8)
        c.text((2.05, low + 0.65), STRUT + f"{t} ms", pos="left", gap=0)
        if t:
            c.segment(f(front(t - 1), -78), f(front(t - 1), -10), color="muted", width=0.8, dash="dashed")
        c.segment(f(front(t), -78), f(front(t), 0), color="ink", width=1.0)
        if t == 3:
            f.axes("", "", "", "", xticks=(0, 50, 100, 150, 200), yticks=(), xat=-80, over=0.1)
    c.text((7.45, 0.45), STRUT + "place along the fibre, mm")

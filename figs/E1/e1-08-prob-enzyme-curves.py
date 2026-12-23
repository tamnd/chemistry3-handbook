"""E1, Chapter 8, fig:lau-exr-enzymes. The speed of two invented enzymes in a short test, for a problem."""

import math

from chb.figlib import FULL, figure
from chb.figlib import physics as ph


def a(t):
    return 100 * math.exp(-((t - 35) / 14) ** 2)


def b(t):
    return 100 * math.exp(-((t - 55) / 16) ** 2)


assert [round(v) for v in (a(30), b(30), a(60), b(60))] == [88, 9, 4, 91]
CROSS = min((abs(a(t / 10) - b(t / 10)), t / 10) for t in range(360, 550))[1]
assert abs(CROSS - 44.3) < 0.2 and 63 <= a(CROSS) <= 65.5, (CROSS, a(CROSS))


@figure("e1-08-prob-enzyme-curves", size=(FULL, 2.2), kind="graph",
        alt="Two curves of speed against temperature. Enzyme A, full line, is fastest at 35 °C. Enzyme B, dashed, is fastest at 55 °C. They cross at about 44 °C.")
def curves(c):
    f = ph.Frame(c, (10, 80), (0, 112), box=(0, 0, 11.8, 4.2))
    f.axes(None, None, xticks=[10, 20, 30, 40, 50, 60, 70, 80], yticks=[0, 20, 40, 60, 80, 100])
    c.curve(f.fn(a), color="#1D4ED8", width=1.7)
    c.curve(f.fn(b), color="#B45309", width=1.7, dash="dashed")
    c.text(f(23.5, 70), "A", pos="left", gap=2, halo=True)
    c.text(f(65.8, 70), "B", pos="right", gap=2, halo=True)
    c.text((5.9, -0.9), "temperature in °C")
    c.text((0.1, 4.5), "speed, best = 100", pos="right", gap=0)
    c.view(-0.9, 12.55, -1.1, 4.75)

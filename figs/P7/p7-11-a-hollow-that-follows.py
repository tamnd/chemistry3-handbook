"""P7, Chapter 11, fig:imp-a-hollow-that-follows. The swing of the concentration for a fast and a slow wave."""

import math

from _p7 import page
from _p7_05 import graph
from _p7_11 import STRUT, D, F, say

from chb.figlib import FULL, figure

J1 = 2.0                                               # A/m^2, that is 0.2 mA/cm^2


def depth(nu):
    return math.sqrt(2 * D / (2 * math.pi * nu))


def swing(x, t, nu):
    """The change of the concentration in mmol/L at the distance x (m) and the time t (parts of a swing)."""
    deep = depth(nu)
    k = complex(1, 1) / deep
    a = J1 / (F * D * k)
    turn = complex(math.cos(2 * math.pi * t), math.sin(2 * math.pi * t))
    arrow = complex(math.cos(x / deep), -math.sin(x / deep)) * math.exp(-x / deep)
    return (a * turn * arrow).real


assert round(depth(100) * 1e6, 1) == 1.5 and round(depth(1) * 1e6) == 15
assert abs(swing(0, 0.125, 1) / swing(0, 0.125, 100) - 10) < 1e-9 and max(range(8), key=lambda n: swing(0, n / 8, 1)) == 1


def eight(c, at, nu, far):
    """Eight moments of one swing out to far (micrometres); at gives the place on the page."""
    for n in range(8):
        pts = [at(far * i / 150, swing(far * 1e-6 * i / 150, n / 8, nu)) for i in range(151)]
        c.curve(pts, width=1.6 if n == 1 else 0.7, color="accent" if n == 1 else "muted")


@figure("p7-11-a-hollow-that-follows", size=(FULL, 2.7), kind="graph",
        alt="Two graphs with the same axes: the change of the concentration in millimoles per litre against the distance from the metal, up to 50 micrometres, at eight moments of one swing. For 1 hertz the "
            "curves swing up to 0.31 at the metal and die away over some 50 micrometres. For 100 hertz they are ten times as small and ten times as short. A lens makes that corner four times larger.")
def hollow(c):
    page(c, FULL, 2.7)
    for k, nu in enumerate((100, 1)):
        x0 = 1.55 + 6.55 * k
        f = graph(c, (0, 50), (-0.36, 0.36), (x0, 1.25, x0 + 5.0, 5.85), (0, 10, 20, 30, 40, 50), (-0.3, 0, 0.3), "distance from the metal, µm",
                  "change, mmol/L", yl=["−0.3", "0", "0.3"])
        c.segment(f(0, 0), f(50, 0), width=0.6)
        eight(c, f, nu, 50)
        c.text((x0 + 4.2, 6.4), STRUT + r"\textbf{" + f"{nu} Hz" + "}")
        if nu == 100:
            corner, lens = [f(0, -0.036), f(5, 0.036)], [(x0 + 2.4, 3.8), (x0 + 2.4 + 4 * 0.5, 3.8 + 4 * 0.46)]
            for a, b in (corner, lens):
                c.path([a, (b[0], a[1]), b, (a[0], b[1])], closed=True, width=0.6)
            for y in (0, 1):
                c.segment((corner[1][0], corner[y][1]), (lens[0][0], lens[y][1]), width=0.4, color="muted")
            o = f(0, 0)
            eight(c, lambda x, y: (lens[0][0] + 4 * (f(x, y)[0] - o[0]), (lens[0][1] + lens[1][1]) / 2 + 4 * (f(x, y)[1] - o[1])), nu, 5)
            say(c, ((lens[0][0] + lens[1][0]) / 2, 3.15), "four times as large", pos="center", gap=0)

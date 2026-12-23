"""B1, Chapter 1, fig:cel-time. The time to cross a distance by chance, x²/(6D) with D = 10 µm²/s, and with a carrier of 1 µm/s."""

import math

from _b1 import STRUT, page
from _b1_01 import crossing

from chb.figlib import FULL, figure
from chb.figlib.tikz import BACK

W = 0.9 * FULL
X0, Y0, DX, DY = 1.75, 1.05, 1.55, 0.355              # the corner is 1 µm and 0.001 s
YEAR = 365.25 * 86400
assert abs(crossing(1) / 0.0167 - 1) < 0.01 and abs(crossing(1e6) / YEAR / 530 - 1) < 0.01 and abs(crossing(60) - 60) < 1e-9


def at(x, t):
    return X0 + DX * math.log10(x), Y0 + DY * (3 + math.log10(t))


@figure("b1-01-time-against-size", size=(W, 2.85), kind="graph",
        alt="A graph with powers of ten on both axes: time against distance. The line for chance goes from 0.017 seconds at 1 micrometre to 530 years at 1 metre. The dashed line for a carrier rises half as steeply, from 1 second to 12 days. They cross at 60 micrometres and one minute.")
def f(c):
    page(c, W, 2.85)
    right, top = at(1e6, 1e11)
    for k, words in enumerate(("1 µm", "10 µm", "100 µm", "1 mm", "1 cm", "10 cm", "1 m")):
        x = X0 + DX * k
        c.segment((x, Y0), (x, top), color="light", width=0.6, layer=BACK)
        c.text((x, Y0), STRUT + words, pos="below", tick=True)
    for t, words in ((0.01, "0.01 s"), (1, "1 s"), (60, "1 min"), (3600, "1 h"), (86400, "1 day"), (YEAR, "1 year"), (100 * YEAR, "100 years")):
        y = at(1, t)[1]
        c.segment((X0, y), (right, y), color="light", width=0.6, layer=BACK)
        c.text((X0 - 0.1, y), STRUT + words, pos="left", gap=0, tick=True)
    c.segment((X0, Y0), (right, Y0), width=0.8)
    c.segment((X0, Y0), (X0, top), width=0.8)
    c.segment(at(1, crossing(1)), at(1e6, crossing(1e6)), color="series1", width=1.6)
    c.segment(at(1, 1), at(1e6, 1e6), color="series2", width=1.6, dash="dashed")
    p = at(60, 60)
    c.circle(p, 0.1, fill="ink", color=None)
    c.text((p[0] + 0.12, p[1] - 0.28), STRUT + "60 µm", pos="right", gap=0, halo=True)
    a, b = at(3e4, crossing(3e4)), at(1e5, 1e5)
    c.text((a[0] - 0.2, a[1] + 0.22), STRUT + "by chance", pos="left", color="series1", gap=0, halo=True)
    c.text((b[0] + 0.05, b[1] - 0.42), STRUT + "carried, 1 µm/s", pos="center", color="series2", gap=0, halo=True)
    c.text(((X0 + right) / 2, 0.25), STRUT + "distance", color="mutedtext")

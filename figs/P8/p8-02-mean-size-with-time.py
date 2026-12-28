from _p8 import EDGE, REPEL, STRUT, dot, page

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

DRY = lambda t: (60 ** 2 + 55 * 3600 * t) ** 0.5  # noqa: E731
WET = lambda t: (60 ** 3 + 219 * 3600 * t) ** (1 / 3)  # noqa: E731
assert round(DRY(1), -1) == 450 and round(WET(1)) == 100 and 4.9 < (1000 ** 2 - 60 ** 2) / 55 / 3600 < 5.1


@figure("p8-02-mean-size-with-time", size=(FULL, 2.9), kind="graph",
        alt="Mean radius in micrometres against time from 0 to 5 hours. The dry foam rises steeply from 60 to 450 after one hour and to 1000 "
            "after five hours. The wet foam rises from 60 to 100 after one hour and to 160 after five hours. Both lines get flatter.")
def mean(c):
    page(c, FULL, 2.9)
    f = ph.Frame(c, (0, 5.2), (0, 1100), box=(1.6, 1.35, 12.6, 6.6))
    f.axes("", "", xticks=range(6), yticks=[0, 250, 500, 750, 1000], grid=True)
    run = [5.2 * (k / 200) ** 2 for k in range(201)]
    for g, ink, name, at in ((DRY, EDGE, "dry foam, 15 percent liquid", (2.4, 580)), (WET, REPEL, "wet foam, 50 percent liquid", (2.4, 330))):
        f.curve((run, [g(t) for t in run]), color=ink, width=2.2)
        dot(c, f(1, g(1)), ink, 0.1)
        c.text(f(*at), STRUT + name, pos="right", gap=0, color=ink)
    c.text(f(1, DRY(1)), "450", pos="above left", gap=3)
    c.text(f(1, WET(1)), "100", pos="above", gap=5)
    c.text(f(2.6, 0) - (0, 0.95), STRUT + "time, hours")
    c.text(f(0, 1100) + (0, 0.3), STRUT + "mean radius, µm", pos="right", gap=0)

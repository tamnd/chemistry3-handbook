"""P7, Chapter 9, fig:way-step-and-current. The voltage jumps once, and the current falls."""

from _p7 import STRUT, page
from _p7_09 import current, names

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

assert [round(1000 * current(t)) for t in (1, 4, 9)] == [144, 72, 48]


@figure("p7-09-step-and-current", size=(FULL, 3.2), kind="graph",
        alt="Two graphs over the same time from minus 2 to 10 seconds. Above: the voltage is low, jumps up at time zero and stays. Below: the current density is zero, jumps up at time zero, "
            "falls quickly and then slowly: 144 microamperes for each square centimetre at 1 second, 72 at 4 seconds.")
def step(c):
    page(c, FULL, 3.2)
    g = ph.Frame(c, (-2, 10), (0, 1), box=(1.5, 5.65, 12.7, 7.2))
    g.axes("", "", "", "", xticks=(), yticks=(), over=0.12)
    c.path([g(-2, 0.15), g(0, 0.15), g(0, 0.8), g(9.9, 0.8)], color="ink", width=2.2)
    c.text((1.5, 7.55), STRUT + "voltage", pos="right", gap=0)
    f = ph.Frame(c, (-2, 10), (0, 400), box=(1.5, 1.2, 12.7, 4.55))
    f.axes("", "", "", "", xticks=(-2, 0, 2, 4, 6, 8, 10), yticks=(0, 100, 200, 300, 400), over=0.12)
    names(c, f, "time, s", r"current density, µA/cm$^2$", down=0.85, up=0.18)
    first = (1000 * current(1) / 400) ** 2
    ts = [first * (10 / first) ** (k / 200) for k in range(201)]
    c.path([f(-2, 0), f(0, 0), f(0, 400)], color="accent", width=2.4)
    f.curve((ts, [1000 * current(t) for t in ts]), color="accent", width=2.4)
    for t in (1, 4):
        f.point(t, 1000 * current(t))
        c.text(f(t, 1000 * current(t)), f"${1000 * current(t):.0f}$", pos=40, gap=4)
    c.text(g(5, 0.48), STRUT + "the voltage stands still", color="mutedtext")
    c.text(f(6.5, 190), STRUT + "the current falls", color="mutedtext")

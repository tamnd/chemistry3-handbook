"""P7, Chapter 9, fig:way-drag-the-time. The profile with its tangent, and the current at the same time. The moving figure is p7-drag-the-time."""

from _p7 import STRUT, page
from _p7_09 import current, layer, names, profile

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

T = 4.0
assert round(1e6 * layer(T)) == 94 and round(1000 * current(T)) == 72


@figure("p7-09-drag-the-time", size=(FULL, 3.0), kind="graph",
        alt="Two graphs. Left: the concentration against the distance after 4 seconds, with the tangent at the metal, which reaches the full value at 94 micrometres. Right: the current density "
            "against the time from 0 to 10 seconds; a dot marks 72 microamperes for each square centimetre at 4 seconds.")
def drag(c):
    page(c, FULL, 3.0)
    f = ph.Frame(c, (0, 200), (0, 1.1), box=(1.0, 1.25, 6.2, 6.4))
    f.axes("", "", "", "", xticks=(0, 50, 100, 150, 200), yticks=(0, 0.5, 1), over=0.12)
    names(c, f, "distance, µm", "part of the full concentration", down=0.85, up=0.2)
    c.segment(f(0, 1), f(200, 1), color="muted", width=0.8, dash="dashed")
    xs = [2 * k for k in range(101)]
    f.curve((xs, [profile(1e-6 * x, T) for x in xs]), color="accent", width=2.3)
    d = 1e6 * layer(T)
    c.segment(f(0, 0), f(d, 1), color="ink", width=1.4, dash="dashed")
    c.segment(f(d, 0), f(d, 1), color="ink", width=0.8)
    c.text(f(d, 0.15), STRUT + "94 µm", pos="right", gap=4)
    g = ph.Frame(c, (0, 10), (0, 400), box=(8.0, 1.25, 12.9, 6.4))
    g.axes("", "", "", "", xticks=(0, 2, 4, 6, 8, 10), yticks=(0, 100, 200, 300, 400), over=0.12)
    names(c, g, "time, s", r"current density, µA/cm$^2$", down=0.85, up=0.2)
    first = (1000 * current(1) / 400) ** 2
    ts = [first * (10 / first) ** (k / 200) for k in range(201)]
    g.curve((ts, [1000 * current(t) for t in ts]), color="accent", width=2.3)
    g.point(T, 1000 * current(T))
    c.text(g(T, 1000 * current(T)), STRUT + "4 s", pos=45, gap=4)
    c.text(f(125, 0.55), STRUT + "after 4 s", pos="right", gap=0, color="mutedtext")

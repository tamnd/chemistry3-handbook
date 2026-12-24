"""P7, Chapter 9, fig:way-root-made-straight. The same current against the time and against one over its root."""

from _p7 import STRUT, page
from _p7_09 import current, names

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

DOTS = (1, 2, 4, 9, 25, 100)
assert [round(1000 * current(t), 1) for t in (1, 100)] == [144.0, 14.4]


@figure("p7-09-root-made-straight", size=(FULL, 3.0), kind="graph",
        alt="Two graphs of the same current density. Left: against the time from 0 to 100 seconds, a curve that falls quickly and then slowly. Right: against one over the root of the time from 0 "
            "to 1, a straight line through zero up to 144. The same six times, 1, 2, 4, 9, 25 and 100 seconds, are marked in both.")
def straight(c):
    page(c, FULL, 3.0)
    f = ph.Frame(c, (0, 100), (0, 160), box=(1.1, 1.3, 6.2, 6.4))
    f.axes("", "", "", "", xticks=(0, 25, 50, 75, 100), yticks=(0, 50, 100, 150), over=0.12)
    names(c, f, "time, s", r"current density, µA/cm$^2$", down=0.9, up=0.2)
    first = (1000 * current(1) / 160) ** 2
    ts = [first * (100 / first) ** (k / 200) for k in range(201)]
    f.curve((ts, [1000 * current(t) for t in ts]), color="accent", width=2.3)
    g = ph.Frame(c, (0, 1), (0, 160), box=(7.9, 1.3, 12.9, 6.4))
    g.axes("", "", "", "", xticks=(0, 0.2, 0.4, 0.6, 0.8, 1), yticks=(0, 50, 100, 150), over=0.12)
    names(c, g, r"$1/\sqrt{t}$, with $t$ in s", r"current density, µA/cm$^2$", down=0.95, up=0.2)
    c.segment(g(0, 0), g(1.08, 1080 * current(1)), color="accent", width=2.3)
    for t in DOTS:
        f.point(t, 1000 * current(t))
        g.point(t**-0.5, 1000 * current(t))
        c.text(g(t**-0.5, 1000 * current(t)), STRUT + f"{t} s", pos=-40 if t < 100 else 100, gap=4)
        if t in (1, 25, 100):
            c.text(f(t, 1000 * current(t)), STRUT + f"{t} s", pos=20 if t == 1 else "above", gap=4)

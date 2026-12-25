"""P7, Chapter 10, fig:duk-unfold-the-duck. One curve against the potential and against the time. The moving figure is p7-unfold-the-duck."""

from _p7 import STRUT, page
from _p7_10 import draw, duck, names, zero

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

CURVE, N = duck()
TIMES = [8 * (k + 0.5) / len(CURVE) for k in range(len(CURVE))]


@figure("p7-10-unfold-the-duck", size=(FULL, 3.0), kind="graph",
        alt="Two graphs of one current. Left, against the potential from minus 200 to 200 millivolts: a duck, with a peak up on the way there and a peak down on the way back. Right, against the time from 0 to 8 seconds: "
            "the same two peaks one after the other, up at 2.3 seconds and down at 6.3 seconds. A dashed line marks the turn at 4 seconds.")
def unfold(c):
    page(c, FULL, 3.0)
    f = ph.Frame(c, (-200, 200), (-200, 250), box=(1.35, 1.25, 6.15, 6.3))
    f.axes("", "", "", "", xticks=(-200, 0, 200), yticks=(-200, -100, 0, 100, 200), over=0.12)
    names(c, f, "potential past the middle, mV", r"µA/cm$^2$", down=0.85, up=0.2)
    zero(c, f)
    curve = [(x, 1000 * y) for x, y in CURVE]
    draw(c, f, curve, N)
    g = ph.Frame(c, (0, 8), (-200, 250), box=(7.7, 1.25, 12.9, 6.3))
    g.axes("", "", "", "", xticks=(0, 2, 4, 6, 8), yticks=(-200, -100, 0, 100, 200), over=0.12)
    names(c, g, "time, s", r"µA/cm$^2$", down=0.85, up=0.2)
    zero(c, g)
    c.segment(g(4, -200), g(4, 250), color="muted", width=1.0, dash="dashed")
    g.curve((TIMES, [p[1] for p in curve]), color="accent", width=2.1)
    c.text(g(4, 225), STRUT + "turn", pos="right", gap=4)

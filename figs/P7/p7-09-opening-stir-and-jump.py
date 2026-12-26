"""P7, Chapter 9, fig:way-opening-stir-and-jump. The current after a step, 20 s in still liquid and then with a turning disc."""

from _p7 import STRUT, page
from _p7_09 import current, disc_layer, disc_limit, layer, names

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

STIR, TURNS = 20.0, 900
JUMP = disc_limit(TURNS) / current(STIR)
assert round(JUMP, 1) == 14.5 and round(1e3 * layer(STIR), 2) == 0.21 and round(1e6 * disc_layer(TURNS), 1) == 14.5


@figure("p7-09-opening-stir-and-jump", size=(FULL, 2.9), kind="graph",
        alt="The current density against the time from 0 to 30 seconds. It starts high, falls quickly and then slowly to 0.03 milliamperes for each square centimetre at 20 "
            "seconds. There the plate starts to turn, and the current jumps to 0.47 and stays there.")
def opening(c):
    page(c, FULL, 2.9)
    f = ph.Frame(c, (0, 30), (0, 0.6), box=(1.4, 1.25, 12.8, 6.3))
    f.axes("", "", "", "", xticks=(0, 5, 10, 15, 20, 25, 30), yticks=(0, 0.2, 0.4, 0.6), over=0.12)
    names(c, f, "time, s", r"current density, mA/cm$^2$", down=0.85, up=0.2)
    first = (current(1) / 0.6) ** 2
    xs = [first * (STIR / first) ** (k / 200) for k in range(201)]
    c.path([*f.pts(xs, [current(x) for x in xs]), f(STIR, disc_limit(TURNS)), f(30, disc_limit(TURNS))], color="accent", width=2.4)
    c.segment(f(STIR, 0), f(STIR, 0.6), color="muted", width=0.8, dash="dashed")
    c.text(f(10, 0.36), STRUT + "nobody moves the liquid")
    c.text(f(25, 0.36), STRUT + "the plate turns")
    c.text(f(10, 0.16), STRUT + "the partner comes too slowly", color="mutedtext")

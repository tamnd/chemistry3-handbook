"""P7, Chapter 9, fig:way-limit-in-the-curve. The curve of Chapter 7 with a ceiling, for two speeds of a turning disc."""

import math

from _p7 import STRUT, page
from _p7_09 import disc_limit, heat, names

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

J0 = 0.01                                         # mA/cm^2


def crossing(mv):
    return J0 * math.exp(0.5 * mv / (1000 * heat()))


def both(mv, turns):
    return 1 / (1 / crossing(mv) + 1 / disc_limit(turns))


assert round(crossing(200), 2) == 0.49 and round(both(400, 900), 3) == 0.458 and round(both(400, 2500), 2) == 0.75


@figure("p7-09-limit-in-the-curve", size=(FULL, 3.1), kind="graph",
        alt="The current density against the voltage away from rest, from 0 to 400 millivolts. A dashed curve, the promise without a limit, shoots up and leaves the picture near 230 millivolts. Two "
            "solid curves begin with it, bend off and become flat: at 0.47 milliamperes for each square centimetre for 900 turns in a minute, and at 0.78 for 2500 turns.")
def limit(c):
    page(c, FULL, 3.1)
    f = ph.Frame(c, (0, 400), (0, 1), box=(1.5, 1.25, 10.0, 6.7))
    f.axes("", "", "", "", xticks=(0, 100, 200, 300, 400), yticks=(0, 0.2, 0.4, 0.6, 0.8, 1), over=0.12)
    names(c, f, "voltage away from rest, mV", r"current density, mA/cm$^2$", down=0.85, up=0.2)
    end = 2000 * heat() * math.log(1 / J0)
    xs = [end * k / 200 for k in range(201)]
    f.curve((xs, [crossing(x) for x in xs]), color="ink", width=1.5, dash="dashed")
    xs = [2 * k for k in range(201)]
    for turns, w in ((900, 2.0), (2500, 2.8)):
        f.curve((xs, [both(x, turns) for x in xs]), color="accent", width=w)
        c.segment(f(250, disc_limit(turns)), f(400, disc_limit(turns)), color="muted", width=0.8, dash="dotted")
        c.text(f(400, both(400, turns)), STRUT + f"{turns} turns", pos="right", gap=5)
        c.text((10.15, f(0, both(400, turns))[1] - 0.42), STRUT + "in a minute", pos="right", gap=0)
    c.text(f(222, 0.9), STRUT + "no limit", pos="left", gap=4)

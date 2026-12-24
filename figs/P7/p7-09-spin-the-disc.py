"""P7, Chapter 9, fig:way-spin-the-disc. The still layer and the limit for 900 turns in a minute. The moving figure is p7-spin-the-disc."""

import math

from _p7 import STRUT, WATER, page, tint
from _p7_09 import PARTNER, disc_layer, disc_limit, metal, names, water

from chb.figlib import BACK, FULL, figure
from chb.figlib import physics as ph

TURNS = 900
assert round(1e6 * disc_layer(TURNS), 1) == 14.5 and round(disc_limit(TURNS), 3) == 0.467


@figure("p7-09-spin-the-disc", size=(FULL, 2.9), kind="graph",
        alt="Left: the metal and the liquid beside it, drawn to the scale of 0 to 30 micrometres. The still layer ends at 14 micrometres, and in it a line shows the concentration rising from zero to full. "
            "Right: the limiting current density against the turns in a minute, 0 to 3600. The curve rises like a root. A dot marks 900 turns and 0.47 milliamperes for each square centimetre.")
def spin(c):
    page(c, FULL, 2.9)
    x0, x1, low, high = 1.1, 6.1, 1.3, 6.1
    k = (x1 - x0) / 30
    d = x0 + k * 1e6 * disc_layer(TURNS)
    metal(c, x0 - 0.5, low, x0, high)
    water(c, d, low, x1, high, 0.8)
    c.path([(x0, low), (d, low), (d, high), (x0, high)], closed=True, color=None, fill=tint(WATER, 0.93), layer=BACK)
    c.segment((d, low), (d, high), color="muted", width=1.0, dash="dashed")
    c.path([(x0, low), (d, high - 0.7), (x1, high - 0.7)], color=PARTNER, width=2.4)
    for v in (0, 10, 20, 30):
        c.segment((x0 + k * v, low), (x0 + k * v, low - 0.1), width=0.8)
        c.text((x0 + k * v, low - 0.1), f"${v}$", pos="below", size="footnotesize", gap=2)
    c.segment((x0, low), (x1, low), width=0.8)
    c.text(((x0 + x1) / 2, low - 0.85), STRUT + "distance from the disc, µm")
    c.text(((x0 + d) / 2, high), STRUT + "still, 14 µm", pos="above", gap=2)
    c.text(((d + x1) / 2, high), STRUT + "mixed", pos="above", gap=2)
    g = ph.Frame(c, (0, 3600), (0, 1), box=(8.0, 1.3, 12.8, 6.1))
    g.axes("", "", "", "", xticks=(0, 900, 1800, 2700, 3600), yticks=(0, 0.2, 0.4, 0.6, 0.8, 1), over=0.12)
    names(c, g, "turns in a minute", r"limit, mA/cm$^2$", down=0.85, up=0.2)
    ns = [3600 * (j / 100) ** 2 for j in range(101)]
    g.curve((ns, [disc_limit(n) if n else 0 for n in ns]), color="accent", width=2.4)
    g.point(TURNS, disc_limit(TURNS))
    c.text(g(TURNS, disc_limit(TURNS)), STRUT + "900 turns", pos=-30, gap=5)
    assert math.isclose(disc_limit(3600), 2 * disc_limit(900))

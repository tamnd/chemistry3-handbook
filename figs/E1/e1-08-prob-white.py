"""E1, Chapter 8, fig:lau-exr-white. The light from two white cloths against the wavelength, for a problem."""

import math

from chb.figlib import FULL, figure
from chb.figlib import physics as ph


def p(x):
    return 90 - 9 * math.exp(-((x - 400) / 70) ** 2)


def q(x):
    return p(x) + (108 - p(440)) * math.exp(-((x - 440) / 20) ** 2)


assert round(q(440)) == 108 and max(p(x) for x in range(400, 701)) < 91


@figure("e1-08-prob-white", size=(FULL, 2.2), kind="graph",
        alt="Two curves between 400 and 700 nm. Cloth P rises slowly from 81 to 90 percent. Cloth Q is the same above 500 nm, but it has a hump that reaches 108 percent at 440 nm.")
def white(c):
    f = ph.Frame(c, (400, 700), (60, 115), box=(0, 0, 11.8, 4.2))
    f.axes(None, None, xticks=[400, 450, 500, 550, 600, 650, 700], yticks=[60, 70, 80, 90, 100, 110])
    c.segment(f(400, 100), f(700, 100), color="muted", width=1.0, dash="dashed")
    c.curve(f.fn(p), color="#B45309", width=1.7)
    c.path([f(400 + 0.5 * k, q(400 + 0.5 * k)) for k in range(191)], color="#1D4ED8", width=1.7, dash="dotted")
    c.text(f(455, 108), "Q", pos="right", gap=2, halo=True)
    c.text(f(452, 79), "P", pos="right", gap=3, halo=True)
    c.text((5.9, -0.9), "wavelength in nm")
    c.text((0.1, 4.5), "light that comes back, in \\%", pos="right", gap=0)
    c.view(-0.9, 12.55, -1.1, 4.75)

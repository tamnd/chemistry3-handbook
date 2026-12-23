"""E1, Chapter 8, fig:lau-sum. The light from a yellowed cloth without and with a brightener: model curves."""

import math

from chb.figlib import FULL, figure
from chb.figlib import physics as ph


def cloth(x):
    """Percent of the light of each wavelength that a yellowed cotton cloth sends back."""
    return 91 - 24 * math.exp(-((x - 400) / 62) ** 2)


def bright(x):
    return cloth(x) + 34 * math.exp(-((x - 440) / 24) ** 2)


assert round(bright(440)) == 109 and cloth(440) < 80 and round(cloth(600)) == 91


@figure("e1-08-yellow-plus-blue", size=(FULL, 2.4), kind="graph",
        alt="Two model curves between 400 and 700 nm. Without a brightener the cloth sends back 67 percent of the violet light and 91 percent of the yellow and red. With "
            "one the curve rises to 109 percent at 440 nm and is the same from 500 nm on.")
def sums(c):
    f = ph.Frame(c, (400, 700), (50, 118), box=(0, 0, 11.8, 4.5))
    f.axes(None, None, xticks=[400, 450, 500, 550, 600, 650, 700], yticks=[60, 80, 100])
    c.segment(f(400, 100), f(700, 100), color="muted", width=1.0, dash="dashed")
    c.curve(f.fn(cloth), color="#B45309", width=1.7)
    c.path([f(400 + 0.5 * k, bright(400 + 0.5 * k)) for k in range(221)], color="#1D4ED8", width=1.7, dash="dotted")
    c.text(f(700, 103.5), "all the light that arrives", pos="left", gap=0, halo=True, color="mutedtext")
    c.text(f(456, 110), "with a brightener", pos="right", gap=1, halo=True)
    c.text(f(462, 77), "without", pos="right", gap=1, halo=True)
    for x, t in ((425, "violet, blue"), (530, "green"), (585, "yellow"), (660, "red")):
        c.text(f(x, 56), r"\strut " + t, color="mutedtext", size="footnotesize", halo=True)
    c.text((5.9, -0.9), "wavelength in nm")
    c.text((0.1, 4.8), "light that comes back, in \\%", pos="right", gap=0)
    c.view(-0.9, 12.55, -1.1, 5.05)

"""E1, Chapter 8, fig:lau-light. The light that a brightener takes and the light that it gives, drawn after two published ranges."""

import math

from chb.figlib import FILL, FULL, figure, tint
from chb.figlib import physics as ph

TAKES, GIVES = (340, 380), (425, 450)                       # nm, dekanic2021
HUMPS = (("it takes", TAKES, "#6D28D9"), ("it gives", GIVES, "#1D4ED8"))


def hump(x, band):
    """A hump that is at half its height at the two ends of the band."""
    m, w = (band[0] + band[1]) / 2, (band[1] - band[0]) / 2
    return 100 * math.exp(-math.log(2) * ((x - m) / w) ** 2)


assert abs(hump(340, TAKES) - 50) < 1e-9 and abs(hump(450, GIVES) - 50) < 1e-9


@figure("e1-08-light-in-light-out", size=(FULL, 2.1), kind="spectrum",
        alt="Two humps on a scale of wavelength from 300 to 500 nm. The light that is taken lies between 340 and 380 nm, in the ultraviolet. The light that is given "
            "lies between 425 and 450 nm, in the blue. A dashed line at 400 nm stands between them.")
def light(c):
    f = ph.Frame(c, (300, 500), (0, 120), box=(0, 0, 12.2, 3.9))
    for words, band, colour in HUMPS:
        xs = [300 + k for k in range(201)]
        c.path([f(300, 0)] + [f(x, hump(x, band)) for x in xs] + [f(500, 0)], closed=True, color=None, fill=tint(colour, 0.75), layer=FILL)
        c.path([f(x, hump(x, band)) for x in xs], color=colour, width=1.6)
        c.text(f(sum(band) / 2, 40), words)
        c.text(f(sum(band) / 2, 24), f"{band[0]} to {band[1]} nm", size="footnotesize")
    c.segment(f(400, 0), f(400, 120), color="muted", width=0.9, dash="dashed")
    f.axes(None, None, xticks=[300, 350, 400, 450, 500], yticks=[])
    c.text(f(397, 118), "ultraviolet, we do not see it", pos="left", gap=2, halo=True)
    c.text(f(403, 118), "light that we see", pos="right", gap=2, halo=True)
    c.text((6.1, -0.9), "wavelength in nm")
    c.view(-0.4, 12.9, -1.1, 4.25)

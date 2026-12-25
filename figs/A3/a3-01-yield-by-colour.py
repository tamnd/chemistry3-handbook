"""A3, Chapter 1, fig:ins-yield. The yield of a diode by colour: a hill with the ends of silicon and invented numbers."""

import math

from _a3 import DISTURB, model, page
from _a3_01 import plot
from chb.figlib import FULL, figure


def hill(nm):
    """An invented yield with a foot at 190 nm and an end at 1100 nm."""
    if nm <= 190 or nm >= 1100:
        return 0.0
    return 0.93 * (1 - math.exp(-(nm - 190) / 230)) * (1 - math.exp(-(1100 - nm) / 62))


@figure("a3-01-yield-by-colour", size=(FULL, 2.5), kind="graph",
        alt="A broad hill. Across: the wavelength from 200 to 1200 nanometres. Up: the yield from 0 to 1. The curve starts near 190 nanometres, rises to "
            "about 0.9 near 900 nanometres and falls steeply to zero at 1100 nanometres. The part that the eye sees, 400 to 700, is marked. A model.")
def hill_of_silicon(c):
    page(c, FULL, 2.5)
    f = plot(c, (1.4, 1.35, 12.6, 5.3), (150, 1250), (0, 1.06), (200, 400, 600, 800, 1000, 1200), (0, 0.5, 1), "wavelength, nm", "yield")
    a, b = f(400, 0), f(700, 1.06)
    c.polygon([tuple(a), (b[0], a[1]), tuple(b), (a[0], b[1])], fill="#FFF7D6", color="#FFF7D6", width=0.1, layer=0)
    c.text(((a[0] + b[0]) / 2, a[1] + 0.35), "what the eye sees", color="mutedtext")
    f.curve(hill, 191, 1099.5, color="#0F6868", width=1.8)
    f.curve(hill, 1100, 1240, color="#0F6868", width=1.8)
    c.text(tuple(f(262, 0.60)), "lost near", color=DISTURB)
    c.text(tuple(f(262, 0.49)), "the surface", color=DISTURB)
    c.text(tuple(f(1178, 0.50)), "too little", color=DISTURB)
    c.text(tuple(f(1178, 0.39)), "energy", color=DISTURB)
    model(c, 13.3, 6.05)

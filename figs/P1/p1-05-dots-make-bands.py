"""P1, Chapter 5, fig:lin-dots-make-bands. Photons behind two narrow slits, simulated with chance numbers: 40, 400 and 4000 of
them. The chance of each place is the brightness that two waves give there, from fig:lin-wave-meets-wave."""

import math
import random

from _p1_05 import NIGHT, colour

from chb.figlib import BACK, FULL, figure
from chb.figlib import physics as ph

COLOURS = "real"   # dark mode of the site keeps them

BANDS = 3.5          # wavelengths of extra way at the edge of the screen, where it is dark


def bright(x):
    """The brightness at the place x (from -1 to 1): two waves with an extra way of BANDS * x wavelengths."""
    return math.cos(math.pi * BANDS * x) ** 2 * math.exp(-(1.1 * x) ** 2)


assert bright(0) == 1 and bright(1 / 7) < 1e-9 and bright(2 / 7) > 0.8 and bright(1) < 1e-9


def photons(n, rng):
    out = []
    while len(out) < n:
        x = rng.uniform(-1, 1)
        if rng.random() < bright(x):
            out.append((x, rng.random()))
    return out


@figure("p1-05-dots-make-bands", size=(FULL, 3.2), kind="graph",
        alt="Three dark strips with red dots. With 40 dots you see no order. With 400 dots, seven upright bands begin to "
            "show. With 4000 dots the seven bands are plain, with dark places between them. Below the strips a curve with "
            "seven hills gives the brightness that two waves make. Its hills stand under the bands.")
def dots_make_bands(c):
    rng = random.Random(1909)
    x0, x1 = 2.0, 12.6
    col = colour(640)

    def px(x):
        return x0 + (x1 - x0) * (x + 1) / 2

    for k, n in enumerate((40, 400, 4000)):
        y1 = 7.4 - 1.95 * k
        y0 = y1 - 1.7
        c.polygon([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], color=None, fill=NIGHT, layer=BACK)
        dots = [(px(x), y0 + 0.06 + 1.58 * y) for x, y in photons(n, rng)]
        c.points(dots, color=col, r=1.1 if n < 1000 else 0.55)
        c.text((x0, (y0 + y1) / 2), str(n), pos="left", gap=6)
    f = ph.Frame(c, (-1, 1), (0, 1), box=(x0, 0.3, x1, 1.5))
    f.curve(bright, -1, 1, color="ink", width=1.1, n=400)
    c.segment((x0, 0.3), (x1, 0.3), color="ink", width=0.7)
    c.text((x0, 0.9), "two waves", pos="left", gap=6, size="footnotesize")
    c.text((x0, 7.75), "photons", pos="left", gap=6, size="footnotesize")
    c.text(((x0 + x1) / 2, 0.3), "place on the screen", pos="below", gap=4, size="footnotesize")

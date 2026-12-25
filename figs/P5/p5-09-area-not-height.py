"""P5, Chapter 9, fig:cfl-area. A narrow band and a broad band with one area."""

import math

from _p5_09 import CAROTENE, FULL, GREEN_A, Frame, W, axes, figure, hill, np, page, say, says

H = 2.8


@figure("p5-09-area-not-height", size=(FULL, H), kind="graph",
        alt="Two hills on one axis of wavenumbers with their tops at the same place. One is narrow and three times as high, the other is broad and low. Both have the same area.")
def draw(c):
    page(c, FULL, H)
    f = Frame(c, (15000, 27000), (0, 3.3), (0.7, 1.4, W - 0.5, 6.4))
    x = np.linspace(15000, 27000, 500)
    axes(c, f, range(16000, 27001, 2000), left=False)
    for h, w, colour in ((1.0, 3600, GREEN_A), (3.0, 1200, CAROTENE)):
        hill(c, f, x, h * np.exp(-4 * math.log(2) * ((x - 21000) / w) ** 2), colour, 0.72, 1.6)
        c.arrow(f(21000 - w / 2, h / 2), f(21000 + w / 2, h / 2), color="ink", width=0.8, both=True)
    say(c, *f(21900, 2.55), "1200 cm⁻¹ wide, three times as high", color=CAROTENE)
    say(c, *f(23000, 0.8), "3600 cm⁻¹ wide", color=GREEN_A)
    say(c, 0.8, 5.7, "the same area,", size="")
    say(c, 0.8, 5.2, "the same strength", size="")
    say(c, 0.7, 0.45, "wavenumber in cm⁻¹, more energy to the right", color="mutedtext")
    says(c, W - 0.3, 0.45, "invented")

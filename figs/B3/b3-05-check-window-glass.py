"""B3, Chapter 5, fig:dmg-check-window. Simplified shapes. Curve 1 is the light that DNA takes, 2 the sunlight on the ground, 3 what a window lets through: under 0.1 at 300 nm and over 0.9 at 350 nm."""

import numpy as np
from _b3 import page
from _b3_01 import plot
from _b3_05 import words
from chb.figlib import FULL, figure


@figure("b3-05-check-window-glass", size=(FULL, 2.4), aspect="auto", kind="spectrum",
        alt="Three curves without names over wavelengths from 240 to 400 nanometres. Curve 1 is high at 260 and falls to nothing at about 320. Curve 2 begins at about 295 and climbs to the right. Curve 3 begins at about 310 and is high from 350 on.")
def check_window_glass(c):
    page(c, FULL, 2.4)
    at = plot(c, 1.2, 1.1, 11.9, 4.5, (240, 400), (0, 1.08), list(range(240, 401, 20)), [0, 1], "wavelength in nm", "share of the highest value", ywords=["0", "1"])
    nm = np.linspace(240, 400, 161)
    curves = ((np.where(nm < 260, 1 - ((260 - nm) / 45) ** 2, np.exp(-((nm - 260) / 24) ** 2 / 1.3)), "#0F6868", "1", 247, 0.75),
              (np.clip(1 / (1 + np.exp(-(nm - 330) / 9)) * (0.55 + 0.45 * (nm - 290) / 110), 0, 1) * (nm > 293), "#C2410C", "2", 346, 0.52),
              (1 / (1 + np.exp(-(nm - 324) / 7)) * 0.97, "#1D4ED8", "3", 327, 0.8))
    for ys, ink, name, u, v in curves:
        c.path([at(a, b) for a, b in zip(nm, ys, strict=True)], color=ink, width=2.4)
        p = at(u, v)
        words(c, p[0], p[1], name, colour=ink)
    glass = curves[2][0]
    if glass[60] > 0.1 or glass[110] < 0.9:
        raise ValueError("the glass is not that of the text")

"""P5, Chapter 9, fig:cfl-check-colour. Four invented spectra for a question."""

import math

from _p5_09 import FULL, Frame, W, figure, hill, np, page, say, says, strip

H = 3.1
BANDS = ([(440, 55, 0.9)], [(535, 50, 0.9)], [(430, 45, 0.9), (655, 45, 0.75)], [(352, 40, 0.9)])


@figure("p5-09-check-which-colour", size=(FULL, H), kind="spectrum",
        alt="Four small spectra from 330 to 700 nm. A has one band at 440 nm. B has one band at 535 nm. C has two bands, at 430 and at 655 nm. D has one band at 352 nm, outside of the visible light.")
def draw(c):
    page(c, FULL, H)
    x = np.linspace(330, 700, 260)
    for k, bands in enumerate(BANDS):
        a, b = 0.6 + 6.5 * (k % 2), 4.75 - 3.3 * (k // 2)
        f = Frame(c, (330, 700), (0, 1), (a, b, a + 5.9, b + 2.2))
        strip(c, f(400, 0)[0], f(700, 0)[0], b - 0.25, b)
        c.segment(f(330, 0), f(700, 0), width=0.9)
        c.segment(f(330, 0), f(330, 1), width=0.9)
        hill(c, f, x, sum(h * np.exp(-4 * math.log(2) * ((x - m) / w) ** 2) for m, w, h in bands), "ink", 0.85, 1.4)
        say(c, a + 5.4, b + 2.0, "ABCD"[k], size="")
        for nm in (400, 500, 600, 700):
            say(c, f(nm, 0)[0], b - 0.5, str(nm), pos="center", size="footnotesize")
    say(c, 0.6, 0.35, "wavelength in nm", color="mutedtext")
    says(c, W - 0.3, 0.35, "invented")

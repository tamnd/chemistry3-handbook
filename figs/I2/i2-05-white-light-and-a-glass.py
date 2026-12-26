"""I2, Chapter 5, fig:hue-three-views. White light meets a coloured solution, in three views."""

import numpy as np
from _i2_05 import bite, colour, formula, glass, light, ray
from _i2_complex import small
from chb.figlib import FULL, figure
from chb.figlib import chem as ch

COLOURS = "real"


@figure("i2-05-white-light-and-a-glass", size=(FULL, 2.4), panels=3, kind="three-views",
        alt="Three views of light and a coloured solution. What you see: seven coloured arrows go into a glass and five come out, and the glass is pink. What the "
            "particles do: complexes in water; light of one colour ends at one of them and the others go past. What the symbols say: the energy of one light "
            "packet is h c divided by the wavelength, and it is equal to the gap.")
def white_light_and_a_glass(see, do, symbols):
    ch.three_views(see, do, symbols, height=9.4)
    waves = (430, 460, 490, 515, 545, 585, 640)
    left = colour(np.power(10.0, -1.2 * bite(502)))
    glass(see, 5.0, 3.5, left, 2.6, 4.2, 0.8)
    for k, nm in enumerate(waves):
        y = 6.4 - 0.36 * k
        see.arrow((0.7, y), (3.6, y), color=light(nm), width=2.0)
        if nm not in (490, 515):
            see.arrow((6.3, y), (9.4, y), color=light(nm), width=2.0)
    see.text((5, 1.5), "all colours go in,", pos="center", color="muted")
    see.text((5, 0.6), "not all come out", pos="center", color="muted")
    for x, y in ((3.2, 7.0), (7.4, 7.0), (5.0, 3.3)):
        small(do, x, y, ["H2O"] * 6, 1.05, 0.36, 0.32)
    ray(do, (0.2, 7.0), (1.7, 7.0), [light(500)], width=2.6)
    ray(do, (0.4, 5.15), (9.6, 5.15), [light(640)], width=2.6)
    ray(do, (0.4, 1.5), (9.6, 1.5), [light(440)], width=2.6)
    do.text((5, 0.6), "one kind is taken", pos="center", color="muted")
    symbols.label((5, 6.3), r"E = \dfrac{hc}{\lambda}", pos="center")
    symbols.label((5, 4.1), formula(r"[M(H_2O)_6]^{3+}"), pos="center", math=False)
    symbols.text((5, 2.4), "taken when $E$ is", pos="center", color="muted")
    symbols.text((5, 1.5), "equal to the gap", pos="center", color="muted")

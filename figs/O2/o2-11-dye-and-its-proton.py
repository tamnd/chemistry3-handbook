"""O2, Chapter 11, fig:dzn-dye-and-proton. The two bands of methyl orange. The peaks are measured, and the form of the hills is for the eye."""

import numpy as np
from _o2 import page
from _o2_11 import RED, hill, light, say

from chb.figlib import FULL, figure

H = 2.8
ACID, BASE = 510, 458                                                  # nm, wikipediamethylorange2026
GOLD = "#A16207"


@figure("o2-11-dye-and-its-proton", size=(FULL, H), aspect="auto", kind="graph",
        alt="Two hills over an axis of wavelength from 380 to 700 nm. The full yellow-brown one, without the proton, has its peak at 458 nm. The dashed red one, with the proton, has its peak at 510 nm. Below the axis a strip has the colour of the light: violet, blue, green, yellow, orange, red.")
def bands(c):
    page(c, FULL, H)
    x = lambda nm: 1.0 + (nm - 380) * 12.0 / 320
    nm = np.linspace(380, 700, 161)
    c.path([(1.0, 1.9), (1.0, 6.75)], color="ink", width=0.8, arrow="->")
    c.path([(1.0, 1.9), (13.3, 1.9)], color="ink", width=0.8, arrow="->")
    say(c, 1.15, 6.75, "how much light is taken", pos="right")
    base = [(x(v), 1.9 + 3.3 * hill(v, BASE)) for v in nm]
    acid = [(x(v), 1.9 + 3.9 * hill(v, ACID)) for v in nm]
    c.curve(base, color=GOLD, width=1.9)
    c.curve(acid, color=RED, width=1.7, dash="dashed")
    for v, high, colour in ((BASE, 3.3, GOLD), (ACID, 3.9, RED)):
        c.segment((x(v), 1.9), (x(v), 1.9 + high), color=colour, width=0.8, dash="dotted")
    say(c, x(BASE) - 0.25, 5.65, "458 nm", GOLD, pos="left")
    say(c, x(ACID) + 0.15, 6.15, "510 nm", RED, pos="right")
    say(c, 9.3, 5.75, "with the proton:", RED, pos="right")
    say(c, 9.3, 5.3, "the solution looks red", RED, pos="right")
    say(c, 9.3, 4.6, "without the proton:", GOLD, pos="right")
    say(c, 9.3, 4.15, "the solution looks yellow", GOLD, pos="right")
    for v in np.arange(380, 700, 4):
        c.polygon([(x(v), 1.05), (x(v + 4.3), 1.05), (x(v + 4.3), 1.45), (x(v), 1.45)], color=None, fill=light(v + 2))
    for v in (400, 500, 600, 700):
        c.segment((x(v), 1.82), (x(v), 1.98), color="ink", width=0.8)
        say(c, x(v), 0.72, str(v))
    say(c, 7.0, 0.25, "wavelength in nm, and the colour of the light")

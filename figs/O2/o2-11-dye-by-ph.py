"""O2, Chapter 11, fig:dzn-dye-by-ph, the still picture: methyl orange at pH 3.5. The moving picture is interactive/dye-by-ph."""

import numpy as np
from _o2 import page
from _o2_11 import CENTRE, GREY, RED, beaker, hill, say, tint

from chb.figlib import FULL, figure

H = 2.75
PKA, PH = 3.47, 3.5
SHARE = 1 / (1 + 10 ** (PH - PKA))                                     # the form with the proton
GOLD, MIX = "#A16207", "#F08A1D"


@figure("o2-11-dye-by-ph", size=(FULL, H), aspect="auto", kind="graph",
        alt="Above, a slider for the pH from 0 to 7, set to 3.5, with a mark from 3.1 to 4.4 where the colour changes. Below on the left, the two hills of methyl orange, each about half as high as it can be, and the thick line of both together. On the right, a glass with an orange solution, and the share with the proton: 48 percent.")
def slider(c):
    page(c, FULL, H)
    x = lambda ph: 1.0 + 1.62 * ph
    c.segment((x(3.1), 6.0), (x(4.4), 6.0), color=tint(MIX, 0.45), width=11)
    c.segment((x(0), 6.0), (x(7), 6.0), color=GREY, width=2.0)
    for v in range(8):
        c.segment((x(v), 5.86), (x(v), 6.0), color=GREY, width=0.8)
        say(c, x(v), 5.55, str(v))
    c.circle((x(PH), 6.0), 0.17, color=CENTRE, width=1.4, fill="white")
    say(c, x(PH), 6.55, "pH 3.5")
    y0, at = 1.0, lambda nm: 0.9 + (nm - 380) * 7.2 / 290
    nm = np.linspace(380, 670, 120)
    c.path([(0.9, y0), (0.9, 4.95)], color="ink", width=0.8, arrow="->")
    c.path([(0.9, y0), (8.4, y0)], color="ink", width=0.8, arrow="->")
    acid, base = (lambda v: 3.6 * SHARE * hill(v, 510)), (lambda v: 3.0 * (1 - SHARE) * hill(v, 458))
    c.curve([(at(v), y0 + acid(v)) for v in nm], color=RED, width=1.4, dash="dashed")
    c.curve([(at(v), y0 + base(v)) for v in nm], color=GOLD, width=1.4)
    c.curve([(at(v), y0 + acid(v) + base(v)) for v in nm], color="ink", width=2.0)
    for v in (400, 500, 600):
        c.segment((at(v), y0 - 0.08), (at(v), y0 + 0.08), color="ink", width=0.8)
        say(c, at(v), 0.67, str(v))
    say(c, 4.6, 0.22, "wavelength in nm")
    say(c, 5.75, 4.1, "both together", pos="right")
    say(c, 6.35, 2.7, "with the proton", RED, pos="right")
    say(c, 1.05, 3.05, "without", GOLD, pos="right")
    beaker(c, 11.1, 2.1, 1.9, 2.3, MIX, 0.7)
    say(c, 11.1, 1.6, "orange")
    say(c, 11.1, 1.05, rf"with the proton: {100 * SHARE:.0f}\,\%")

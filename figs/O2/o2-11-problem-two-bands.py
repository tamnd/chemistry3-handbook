"""O2, Chapter 11, fig:dzn-problem-bands. Two curves without a name, with the peaks at 458 and 510 nm. The form is for the eye."""

import numpy as np
from _o2 import page
from _o2_11 import CENTRE, OUT, hill, say

from chb.figlib import FULL, figure

H = 2.5


@figure("o2-11-problem-two-bands", size=(FULL, H), aspect="auto", kind="graph",
        alt="A graph of absorbance over the wavelength from 380 to 700 nm. Curve 1, full, has its peak at 458 nm and is near zero from 580 nm on. Curve 2, dashed, has its peak at 510 nm and is a little higher. They cross at about 478 nm.")
def curves(c):
    page(c, FULL, H)
    x = lambda nm: 1.0 + (nm - 380) * 12.0 / 320
    nm = np.linspace(380, 700, 161)
    for v in range(400, 701, 50):
        c.segment((x(v), 1.2), (x(v), 5.6), color="light", width=0.6)
        say(c, x(v), 0.88, str(v))
    c.path([(1.0, 1.2), (1.0, 6.0)], color="ink", width=0.8, arrow="->")
    c.path([(1.0, 1.2), (13.3, 1.2)], color="ink", width=0.8, arrow="->")
    say(c, 1.15, 6.0, "absorbance", pos="right")
    c.curve([(x(v), 1.2 + 3.3 * hill(v, 458)) for v in nm], color=OUT, width=1.9)
    c.curve([(x(v), 1.2 + 3.9 * hill(v, 510)) for v in nm], color=CENTRE, width=1.9, dash="dashed")
    say(c, x(425), 4.65, "curve 1", OUT)
    say(c, x(545), 5.05, "curve 2", CENTRE)
    say(c, 7.0, 0.3, "wavelength in nm")

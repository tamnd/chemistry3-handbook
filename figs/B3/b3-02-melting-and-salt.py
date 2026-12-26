"""B3, Chapter 2, fig:dhm-melting-and-salt. The melting temperature of the helix of AGCCTTTGTGAACCAACACC against the salt, computed with the law of the chapter. The moving figure is interactive/slide-the-salt."""

import math

from _b3 import DNA, EDGE, note, page, tint
from _b3_01 import plot, words
from _b3_02 import TWENTY, melts
from chb.figlib import FULL, figure


@figure("b3-02-melting-and-salt", size=(FULL, 2.9), aspect="auto", kind="graph",
        alt="A nearly straight line rises over a logarithmic axis of the salt, from 49.5 degrees at 0.01 through 57.2 at 0.05 and 62.7 at 0.15 to 72.7 degrees at 1 mole per litre.")
def melting_and_salt(c):
    page(c, FULL, 2.9)
    xs = [0.01, 0.03, 0.1, 0.3, 1]
    at = plot(c, 1.2, 1.25, 11.9, 5.2, (-2, 0), (45, 80), [math.log10(x) for x in xs], [45, 50, 55, 60, 65, 70, 75, 80], "", "half of the helices are open at, °C", xwords=[f"{x:g}" for x in xs])
    words(c, 13.1, 0.42, "salt, mol/L", "left")
    f = lambda e: melts(*TWENTY, 10 ** e)
    x0, x1 = at(-2, 45)[0], at(-1, 45)[0]
    a, b = at(-2, f(-2)), at(-1, f(-1))
    c.path([a, (x1, a[1]), b], color=EDGE, width=1.0, dash="dashed")
    words(c, (x0 + x1) / 2, a[1] - 0.28, "ten times more salt")
    words(c, x1 + 0.12, (a[1] + b[1]) / 2, f"{f(-1) - f(-2):.0f} degrees more", "right")
    c.path([at(-2 + k / 20, f(-2 + k / 20)) for k in range(41)], color=DNA, width=2.2)
    for salt, want in ((0.01, 49.5), (0.05, 57.2), (0.15, 62.7), (1, 72.7)):
        t = f(math.log10(salt))
        if abs(t - want) > 0.06:
            raise ValueError(f"{t} is not the number of the text")
        p = at(math.log10(salt), t)
        c.circle(p, 0.1, fill="white", color=DNA, width=1.6)
        if salt == 0.01:
            words(c, p[0] + 0.05, p[1] + 0.35, f"{want}", "right", DNA)
        else:
            words(c, p[0] - 0.12, p[1] + 0.32, f"{want}", "left", DNA)
    note(c, 11.0, 0.42, "computed for 1 µmol/L of strands")

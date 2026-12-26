"""B3, Chapter 12, fig:pcr-salt. The melting temperature of the two primers of Table H against the salt, for 1 umol/L of strands. The moving figure is interactive/salt-under-two-arrows."""

import math

from _b3 import GREY, page
from _b3_01 import plot, words
from _b3_12 import TO_LEFT, TO_RIGHT
from _b3_numbers import TO_THE_LEFT, TO_THE_RIGHT, melting
from chb.figlib import FULL, figure


@figure("b3-12-salt-under-two-arrows", size=(FULL, 2.7), aspect="auto", kind="graph",
        alt="Melting temperature against the salt from 0.01 to 1 mol/L on a log scale. Two lines lie almost on each other. They climb from 49.5 to 73 degrees C. At 0.05 mol/L both are at 57.")
def salt(c):
    page(c, FULL, 2.7)
    ticks = [0.01, 0.02, 0.05, 0.1, 0.2, 0.5, 1]
    at = plot(c, 1.3, 1.2, 9.0, 4.85, (-2, 0), (45, 75), [math.log10(t) for t in ticks], [45, 50, 55, 60, 65, 70, 75], "salt, mol/L", "melting temperature, °C", xwords=[f"{t:g}" for t in ticks])
    for primer, ink, dash in ((TO_THE_RIGHT[0], TO_RIGHT, "solid"), (TO_THE_LEFT[0], TO_LEFT, "dashed")):
        c.path([at(-2 + k / 20, melting(primer, salt=10 ** (-2 + k / 20))) for k in range(41)], color=ink, width=2.0, dash=dash)
    p = at(math.log10(0.05), 57.2)
    c.segment((p[0], 1.2), p, color=GREY, width=0.8, dash="dashed")
    c.segment((1.3, p[1]), p, color=GREY, width=0.8, dash="dashed")
    c.circle(p, 0.1, fill="white", color=GREY, width=1.2)
    words(c, p[0] + 0.25, p[1] - 0.25, "57 °C in 0.05 mol/L", "right")
    words(c, 10.5, at(0, 73.6)[1], "arrow to the left", "right", TO_LEFT)
    words(c, 10.5, at(0, 71)[1], "arrow to the right", "right", TO_RIGHT)

"""P1, Chapter 9, fig:bon-weigh-the-runners. One mole of the loose things in copper: measured, and the two suspects."""

import math

from _p1_09 import COPPER, MARK, PULL

from chb.figlib import FULL, figure

# grams for one mole: measured by Tolman and Stewart, an electron, a copper ion
MEASURED, ELECTRON, ION = 0.52e-3, 5.4858e-4, 63.546
assert round(ION / ELECTRON) > 100_000
TICKS = ((1e-4, "0.1 mg"), (1e-3, "1 mg"), (1e-2, "10 mg"), (1e-1, "0.1 g"), (1, "1 g"), (10, "10 g"), (100, "100 g"))
S = 1.55


def at(m):
    return S * (math.log10(m) + 4)


@figure("p1-09-weigh-the-runners", size=(FULL, 1.75), kind="graph",
        alt="A scale of masses from 0.1 milligram to 100 grams in steps of ten. The measured mass of one mole of the loose "
            "things, 0.52 milligram, stands next to the electrons at 0.55 milligram. The copper ions stand far to the right at 64 grams.")
def weigh_the_runners(c):
    c.segment((-0.2, 0), (at(100) + 0.3, 0), width=1.0)
    for m, words in TICKS:
        c.segment((at(m), -0.09), (at(m), 0.09), width=0.8)
        c.text((at(m), -0.1), words, pos="below", gap=3)
    c.arrow((at(MEASURED), 1.5), (at(MEASURED), 0.12), color=MARK, width=1.8)
    c.text((at(MEASURED), 1.55), "measured with the coil: 0.52 mg", pos="above", color=MARK, gap=2)
    c.point((at(ELECTRON), 0), r=3.0, color=PULL)
    c.text((at(ELECTRON) + 0.12, 0.45), "electrons: 0.55 mg", pos="right", color=PULL, gap=2)
    c.point((at(ION), 0), r=4.5, color=COPPER)
    c.text((at(ION), 0.45), "copper ions: 64 g", pos="center", color=COPPER)
    a, b = at(ELECTRON), at(ION)
    c.arrow((a, -0.95), (b, -0.95), both=True, color="muted", width=0.8)
    c.text(((a + b) / 2, -0.95), "more than 100 000 times", halo=True, color="muted")

"""S13, Chapter 4, fig:iso-spectrum-lead. The mass spectrum of lead: four isotopes, and the first has almost no height."""

from _s13 import page
from _s13_04 import ISO, bars

from chb.figlib import FULL, figure

assert round(sum(s for *_, s in ISO["Pb"]), 1) == 100


@figure("s13-04-spectrum-lead", size=(FULL, 2.3), kind="graph",
        alt="A graph with the mass from 203 to 209 u and the share of the atoms in percent. The bars have 1.4 percent at 204, 24.1 at 206, 22.1 "
            "at 207 and 52.4 at 208. At 205 there is none.")
def lead(c):
    page(c, FULL, 2.3)
    bars(c, "Pb", (2.4, 1.2, 12.0, 4.9), 203, 209, range(203, 210), full=60, w=0.5)
    c.text((2.4, 5.4), "share of the atoms, percent", pos="right", gap=0)

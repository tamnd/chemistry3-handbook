"""S15, Chapter 2, fig:doz-three-views-one-mole. One mole of water in the three views."""

from _s15_02 import N_A, sci, tumbler

from chb.figlib import FULL, figure
from chb.figlib import chem as ch

MOLES = 18.02 / (2 * 1.008 + 16.00)
assert round(MOLES, 3) == 1.0


@figure("s15-02-three-views-one-mole", size=(FULL, 2.5), panels=3, kind="three-views",
        alt="One mole of water in three views. What you see: a glass with a small sip of water, 18 mL or 18.0 g. What the particles do: twelve molecules of water, close together with no order, moving. "
            "What the symbols say: 1 mol H2O, and N equals 6.02 times ten to the 23.")
def views(see, do, symbols):
    ch.three_views(see, do, symbols, height=9.0)
    tumbler(see, 5.0, 2.4, 3.6, 5.0, 0.2)
    see.text((5.0, 1.2), "18 mL, 18.0 g", pos="center")
    v = ch.box(do, 0.7, 2.2, 9.3, 7.7)
    ch.fill(do, v, {"H2O": 12}, r=0.42, state="liquid", seed=4)
    do.text((5.0, 1.2), "they move all the time", pos="center")
    symbols.label((5.0, 6.2), r"1\ \mathrm{mol}\ \mathrm{H_2O}", pos="center", size="large")
    symbols.label((5.0, 3.9), "N = " + sci(N_A), pos="center")
    symbols.text((5.0, 1.2), "of molecules", pos="center")

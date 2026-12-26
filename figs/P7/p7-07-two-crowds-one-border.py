"""P7, Chapter 7, fig:btv-two-crowds-one-border. A silver strip at rest in three views."""

from _p7 import METAL, OXIDIZED, REDUCED, STRUT, liquid, plate, vessel
from _p7_07 import crystal, silver_ion

from chb.figlib import FULL, figure
from chb.figlib import particles as pt

COLOURS = "real"


@figure("p7-07-two-crowds-one-border", size=(FULL, 2.3), panels=3, kind="three-views",
        alt="Three views of one silver strip at rest. What you see: a strip in water, nothing changes. What the particles do: three silver ions land "
            "on the metal and three atoms leave it as ions. What the symbols say: the current of the oxidation is plus j zero, the current of the "
            "reduction is minus j zero, and the sum is zero.")
def two_crowds(see, do, symbols):
    pt.three_views(see, do, symbols, height=9.4)
    liquid(see, 1.6, 1.2, 8.4, 5.4)
    plate(see, 4.4, 2.0, 5.6, 8.0, METAL)
    vessel(see, 1.6, 1.2, 8.4, 6.4)
    see.text((5.9, 7.4), STRUT + "silver", pos="right", gap=0)
    see.text((5.0, 0.55), STRUT + "nothing changes", pos="center")

    liquid(do, 3.6, 1.2, 9.4, 8.4)
    crystal(do, 0.9, 1.75, 3, 7, 0.5)
    for y in (2.75, 4.75, 6.75):
        silver_ion(do, 7.9, y, 0.5)
        do.arrow((7.2, y), (3.6, y), color=REDUCED, width=1.2, dash="dashed")
    for y in (1.75, 3.75, 5.75):
        silver_ion(do, 7.9, y, 0.5)
        do.arrow((3.6, y), (7.2, y), color=OXIDIZED, width=1.2)
    do.text((5.0, 0.55), STRUT + "three land, three leave", pos="center")

    symbols.text((5, 8.4), STRUT + "atoms leave")
    symbols.label((5, 7.2), r"+j_0", pos="center", color=OXIDIZED)
    symbols.text((5, 5.7), STRUT + "ions land")
    symbols.label((5, 4.5), r"-j_0", pos="center", color=REDUCED)
    symbols.segment((1.6, 3.5), (8.4, 3.5), color="muted", width=0.6)
    symbols.label((5, 2.4), r"j_0 - j_0 = 0", pos="center")

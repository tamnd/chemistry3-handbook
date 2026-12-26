"""O2, Chapter 4, fig:gri-changes-sides. Charge maps of bromomethane and methylmagnesium bromide, with the charges of data/O2/calculated-gri."""

import _o2_charge
from _o2 import page
from _o2_04 import rec, say
from _o2_04_data import charges, places
from _o2_charge import chargemap, strip

from chb.figlib import FULL, figure

H = 2.35
_o2_charge.RADIUS.setdefault("Mg", 1.73)


@figure("o2-04-carbon-changes-sides", size=(FULL, H), kind="structure",
        alt="Two charge maps with the carbon atom at the left. In bromomethane the end with carbon and its hydrogen atoms is blue, poor, and the bromine end is pale red. In methylmagnesium "
            "bromide the end with carbon is nearly white with a red edge, the magnesium in the middle is strongly blue, and the bromine end is red.")
def sides(c):
    page(c, FULL, H)
    for x, name, words in ((3.1, "bromomethane", "bromomethane"), (9.5, "methylmagnesium-bromide", "methylmagnesium bromide")):
        spots = chargemap(c, rec(name), charges(name), at=(x, 3.75), scale=0.6, xyz=places(name))
        mg = name.startswith("methyl")
        for n, symbol in ((1, "C"), (2, "Mg" if mg else "Br"), (3, "Br" if mg else "")):
            if symbol:
                say(c, spots[n - 1][0], spots[n - 1][1] + 0.27, symbol)
        say(c, x, 1.35, words, "mutedtext")
    strip(c, 4.7, 0.3, 4.0)

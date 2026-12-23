"""S13, Chapter 6, fig:tea-helium-to-lithium. Why the third electron is cheap."""

from _s13_06 import PRICES
from _s13_06_pair import pair

from chb.figlib import FULL, figure

assert f"{PRICES['Li'][1]:.1f}" == "75.6" and f"{PRICES['He'][0]:.1f}" == "24.6"


@figure("s13-06-helium-to-lithium", size=(FULL, 2.3), kind="drawing",
        alt="Left, helium: a nucleus with 2 plus and one ring with 2 electrons, first price 24.6 electronvolts. Right, lithium: a "
            "nucleus with 3 plus, the same ring with 2 electrons, and one new electron on a second ring, first price 5.39 "
            "electronvolts. The new electron is farther out, and two electrons stand between.")
def he_li(c):
    pair(c, 2.3, "He", "Li", 0.75, 0.85, "The new electron is farther out, and 2 electrons stand between.")

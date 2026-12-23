"""S13, Chapter 6, fig:tea-pull-costs-energy. The energy that is paid while one electron moves away from one plus charge."""

from _s13 import page
from _s13_06 import PRICES

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

K = 1.439964                       # eV nm: the energy between two charges of the proton at 1 nm, from CODATA 2022
ALL = PRICES["Na"][0]
START = K / ALL                    # nm: from here the way out costs just the first price of sodium
assert round(START, 2) == 0.28


def paid(r):
    return ALL - K / r


assert abs(paid(2 * START) / ALL - 0.5) < 1e-9 and round(paid(2.0), 1) == 4.4


@figure("s13-06-pull-costs-energy", size=(FULL, 2.6), kind="graph",
        alt="The energy that has been paid, against the distance of the electron from the middle of the atom. The curve starts at "
            "zero at 0.28 nanometres, climbs steeply and then bends over. At twice the distance half of the price is paid. Far "
            "away the curve comes close to a dashed line at 5.139 electronvolts.")
def paid_graph(c):
    page(c, FULL, 2.6)
    f = ph.Frame(c, (0, 2.6), (0, 6), box=(1.3, 1.0, 11.6, 5.9))
    f.axes(r"\text{Distance}", r"\text{Energy paid}", "nm", "eV", xticks=(0, 0.5, 1, 1.5, 2, 2.5), yticks=range(0, 7), grid=True)
    f.curve(paid, START, 2.6, width=1.5)
    c.path([f(0, ALL), f(2.6, ALL)], color="ink", width=0.8, dash="dashed")
    c.text(f(0.08, ALL + 0.12), "the whole price, 5.139 eV", pos="above right", gap=1)
    c.point(f(START, 0), r=2.6)
    c.text(f(START, 0) + (0.15, 0.25), "start", pos="right")
    c.point(f(2 * START, ALL / 2), r=2.6)
    c.text(f(2 * START, ALL / 2) + (0.12, -0.12), "twice as far: half is paid", pos="right")

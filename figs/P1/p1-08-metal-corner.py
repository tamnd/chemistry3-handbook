"""P1, Chapter 8, fig:pul-metal-corner. The main groups in shades of the first ionization energy, and the border of the metals."""

from _p1_08 import FIRST

from chb.figlib import FULL, figure
from chb.figlib.ptable import group, period, ptable

# eV: NIST Atomic Spectra Database, version 5.12, as in p1-08-opening
MORE = {"Ga": 5.999302, "Ge": 7.899435, "As": 9.78855, "Se": 9.752368, "Br": 11.81381, "Kr": 13.999606, "Rb": 4.177128,
        "Sr": 5.694867, "In": 5.786356, "Sn": 7.343918, "Sb": 8.608389, "Te": 9.009808, "I": 10.451236, "Xe": 12.129844,
        "Cs": 3.893906, "Ba": 5.211665, "Tl": 6.108287, "Pb": 7.41668, "Bi": 7.285516, "Po": 8.41807, "At": 9.31751,
        "Rn": 10.7485}
METALS = {"Li", "Be", "Na", "Mg", "Al", "K", "Ca", "Ga", "Rb", "Sr", "In", "Sn", "Cs", "Ba", "Tl", "Pb", "Bi", "Po"}


@figure("p1-08-metal-corner", size=(FULL, 2.9), kind="periodic-table",
        alt="The main groups of the periodic table, shaded by the first ionization energy. The lightest cells, below 8 "
            "electronvolts, fill the lower left. A thick line runs like a staircase from boron to polonium. Left of it stand the "
            "metals. All of them but beryllium and polonium are in the light cells, and on the other side only germanium is.")
def corner(c):
    prices = {**FIRST, **MORE}
    low = {s for s, e in prices.items() if e < 8}
    assert METALS - low == {"Be", "Po"} and low - METALS == {"Ge"}
    ptable(c, prices, [3.5, 6, 8, 11, 14, 25], title="first ionization energy in eV", only=set(prices))
    edge = []
    for p in range(2, 7):
        last = max(group(s) for s in METALS if period(s) == p)
        x = (12 if last < 3 else last) + 0.5
        edge += [(x, -p + 0.5), (x, -p - 0.5)]
    c.path(edge, color="ink", width=2.2)
    c.text((7.5, -4.5), "metals", pos="center")
    c.text((16.0, -0.9), "not metals", pos="center")

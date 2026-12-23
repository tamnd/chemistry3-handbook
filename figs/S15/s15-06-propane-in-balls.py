"""S15, Chapter 6, fig:lou-propane-in-balls. One molecule of propane and five of oxygen, and what becomes of them."""

from _s15 import MARK, page
from _s15_06 import atoms, crowd, eq, parse, write

from chb.figlib import FULL, figure

LINE = "C3H8 + 5 O2 -> 3 CO2 + 4 H2O"
N = [atoms(s) for s in parse(LINE)]
assert N[0] == {"C": 3, "H": 8, "O": 10} == N[1] and sum(N[0].values()) == 21


@figure("s15-06-propane-in-balls", size=(FULL, 2.2), kind="particles",
        alt="Left a box with one molecule of propane and five molecules of oxygen. Right a box with three molecules of carbon dioxide and four of water. Each box has 3 C, 8 H and 10 O, 21 atoms.")
def f(c):
    page(c, FULL, 2.2)
    crowd(c, 0.3, 1.3, 5.9, 4.7, {"C3H8": 1, "O2": 5}, r=0.27, seed=6)
    crowd(c, 7.6, 1.3, 13.2, 4.7, {"CO2": 3, "H2O": 4}, r=0.27, seed=4)
    c.arrow((6.2, 3.0), (7.3, 3.0), color=MARK, width=1.6)
    for x in (3.1, 10.4):
        c.text((x, 5.1), "3 C, 8 H, 10 O: 21 atoms")
    write(c, 6.75, 0.6, eq(LINE), "Large")

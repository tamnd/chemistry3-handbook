"""P2, Chapter 13, fig:sea-seesaw. At fixed alkalinity carbonate goes down when carbon dioxide goes up."""

from _p2_13 import CARB, GAS, LAST, constants, find_ph, shares

from chb.figlib import FULL, figure
from chb.figlib import physics as pl

A, K = LAST[3] * 1e-6, constants(*LAST[:2])


def part(c, j):
    return shares(find_ph(A, c * 1e-6, K), K)[j] * c


LO, HI = 1900, 2300
for _ in range(50):
    m = (LO + HI) / 2
    LO, HI = (m, HI) if part(m, 0) < part(m, 2) else (LO, m)
assert round(LO) == 2278 and round(part(LO, 0)) == 60
assert all(part(c + 10, 2) < part(c, 2) and part(c + 10, 0) > part(c, 0) for c in range(1900, 2300, 10))


@figure("p2-13-seesaw", size=(FULL, 2.6), kind="graph", aspect="auto",
        alt="Two curves against the total carbon from 1900 to 2300, with the alkalinity held at 2305. Carbonate falls from 282 to 52. "
            "Carbon dioxide rises from 7 to 70. They cross near 2280. A dot on each at 2002, the year 2023: 215 and 11.")
def seesaw(c):
    f = pl.Frame(c, (1900, 2300), (0, 320))
    f.axes("\\text{total carbon}", "", xunit="µmol/kg", xticks=range(1900, 2301, 100), yticks=(0, 100, 200, 300))
    for j, col, at, words in ((2, CARB, (2090, 240), "CO_3^{2-}"), (0, GAS, (2150, 58), "CO_2")):
        f.curve(lambda x, j=j: part(x, j), 1900, 2300, color=col, width=1.8)
        c.label(f(*at), f"\\mathrm{{{words}}}\\ \\text{{(µmol/kg)}}", pos="center", color=col)
        c.points([f(LAST[2], part(LAST[2], j))], color="ink", r=2.6)
    c.text(f(LAST[2] + 5, 232), "2023", pos="right", gap=0)

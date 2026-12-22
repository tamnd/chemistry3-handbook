"""P2, Chapter 13, fig:sea-two-knobs. The pH on the map of total carbon and alkalinity, and the three ways to walk on it."""

from _p2_13 import CARB, GAS, LAST, MARK, SHELL, charge, constants, find_ph

from chb.figlib import FULL, figure
from chb.figlib import physics as pl

A, C, K = LAST[3], LAST[2], constants(*LAST[:2])


def ph(c, a):
    return find_ph(a * 1e-6, c * 1e-6, K)


assert [round(ph(C + dc, A + da), 2) for dc, da in ((0, 0), (50, 0), (-50, -100), (50, 100))] == [8.04, 7.95, 7.96, 8.1]


@figure("p2-13-two-knobs", size=(FULL, 3.5), kind="graph", aspect="auto",
        alt="A map with total carbon from 1900 to 2120 across and alkalinity from 2180 to 2430 up. Slanting lines of equal pH, from "
            "7.8 at the lower right to 8.3 at the upper left. From the dot of today, 2002 and 2305, three arrows: "
            "gas goes in, straight to the right, pH 7.95. A shell is made, down and to the left, pH 7.96. A shell dissolves, "
            "up and to the right, pH 8.10.")
def two_knobs(c):
    f = pl.Frame(c, (1900, 2120), (2180, 2430), box=(0.9, 0.6, 9.4, 6.0))
    f.axes("\\text{total carbon}", "\\text{alkalinity}", xunit="µmol/kg", yunit="µmol/kg", xticks=range(1900, 2121, 50), yticks=range(2200, 2401, 50))
    for i in range(6):
        p = 7.8 + 0.1 * i
        ends = [x for x in range(1900, 2121) if 2180 <= charge(10 ** -p, x * 1e-6, K) * 1e6 <= 2430]
        c.segment(*(f(x, charge(10 ** -p, x * 1e-6, K) * 1e6) for x in (ends[0], ends[-1])), color=MARK, width=0.8)
        q = ends[-1] - 8
        c.text(f(q, charge(10 ** -p, q * 1e-6, K) * 1e6), f"{p:.1f}", pos="center", color=MARK, halo=True, tick=True)
    for dc, da, col, words, at, side in ((50, 0, GAS, "gas goes in", (2056, 2302), "right"),
                                         (-50, -100, SHELL, "a shell is made", (1955, 2196), "right"),
                                         (50, 100, CARB, "a shell dissolves", (2049, 2386), "right")):
        c.arrow(f(C, A), f(C + dc, A + da), color=col, width=1.8)
        c.text(f(*at), words, pos=side, gap=0.05, color=col, halo=True)
    c.points([f(C, A)], color="ink", r=2.8)
    c.text(f(C - 4, A + 6), "2023", pos="left", gap=0.05, halo=True)

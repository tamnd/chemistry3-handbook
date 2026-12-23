"""P4, Chapter 6, fig:nev-check-short-way. Three mechanisms with their constants, for a decision by eye."""

from _p4_06 import BACK, FORWARD, FULL, page, sign

from chb.figlib import figure

SETS = ((2, 500, 5), (2, 50, 50), (2, 5, 500))
assert [km / k2 for _, km, k2 in SETS] == [100, 1, 0.01]


@figure("p4-06-check-short-way", size=(FULL, 2.4), kind="mechanism",
        alt="Three rows, each with A, B and C. In all of them A opens with 2 per second. Row 1: back with 500, on with 5. Row 2: back with 50, on with "
            "50. Row 3: back with 5, on with 500. Thicker arrows belong to larger constants.")
def way(c):
    page(c, FULL, 2.4)
    for i, (k1, km, k2) in enumerate(SETS):
        y = 5.0 - 1.95 * i
        c.label((0.5, y), str(i + 1), pos="center", color="muted")
        for x, k in ((2.2, "A"), (6.9, "B"), (11.6, "C")):
            sign(c, (x, y), k, 0.24)
            c.label((x, y - 0.55), "\\mathrm{" + k + "}", pos="center")
        wide = {2: 0.8, 5: 1.0, 50: 1.9, 500: 3.2}
        c.arrow((2.8, y + 0.16), (6.3, y + 0.16), color=FORWARD, width=wide[k1])
        c.arrow((6.3, y - 0.16), (2.8, y - 0.16), color=BACK, width=wide[km])
        c.arrow((7.5, y), (11.0, y), color=FORWARD, width=wide[k2])
        c.label((4.55, y + 0.22), str(k1), pos="above", gap=3, color=FORWARD, tick=True)
        c.label((4.55, y - 0.24), str(km), pos="below", gap=3, color=BACK, tick=True)
        c.label((9.25, y + 0.1), str(k2), pos="above", gap=3, color=FORWARD, tick=True)

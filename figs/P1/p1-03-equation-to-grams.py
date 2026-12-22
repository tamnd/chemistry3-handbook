"""P1, Chapter 3, fig:lim-equation-to-grams. One equation in three rows: molecules, moles, grams."""

from _p1_03 import AMMONIA, molar

from chb.figlib import FULL, figure, tint
from chb.figlib import chem as ch

COLOURS = "real"

N, H, NH3 = tint("#2B3FC2", 0.55), tint("ink", 0.88), tint("#0F766E", 0.62)
GRAMS = {s: n * molar(s) for side in AMMONIA for s, n in side.items()}
assert {s: round(m, 3) for s, m in GRAMS.items()} == {"N2": 28.014, "H2": 6.048, "NH3": 34.062}

ALT = ("Three rows for N2 + 3 H2 to 2 NH3. Molecules: one of nitrogen and three of hydrogen, then two of ammonia. "
       "Moles: bars of 1 and 3 on the left, and a bar of 2 on the right, half as long together. Grams: bars of 28.01 "
       "and 6.05 on the left, and one of 34.06 on the right, together just as long.")


def bar(c, x, y, parts, unit, h=0.62):
    """Bars side by side from (x, y): (length, colour, words) for each."""
    for size, colour, words in parts:
        wide = size * unit
        c.polygon([(x, y), (x + wide, y), (x + wide, y + h), (x, y + h)], fill=colour, width=0.8)
        c.text((x + wide / 2, y + h / 2), words)
        x += wide


@figure("p1-03-equation-to-grams", size=(FULL, 2.15), alt=ALT, kind="graph")
def equation_to_grams(c):
    left, right = 2.2, 9.0
    for y, words in ((3.3, "molecules"), (1.6, "moles"), (0.1, "grams")):
        c.text((0, y + 0.31), words, pos="right", gap=0, color="mutedtext")
        c.arrow((7.7, y + 0.31), (8.6, y + 0.31))
    ch.molecule(c, (left + 0.55, 3.61), "N2", r=0.4, turn=20)
    for k in range(3):
        ch.molecule(c, (left + 1.95 + 1.3 * k, 3.61), "H2", r=0.4, turn=40 * k - 20)
    for k in range(2):
        ch.molecule(c, (right + 0.7 + 1.7 * k, 3.61), "NH3", r=0.4, turn=25 * k)
    bar(c, left, 1.6, [(1, N, "1"), (3, H, "3")], 1.25)
    bar(c, right, 1.6, [(2, NH3, "2")], 1.25)
    u = 5.0 / 34.062
    bar(c, left, 0.1, [(GRAMS["N2"], N, "28.01"), (GRAMS["H2"], H, "6.05")], u)
    bar(c, right, 0.1, [(GRAMS["NH3"], NH3, "34.06")], u)

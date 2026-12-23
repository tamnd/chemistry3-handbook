"""P3, Chapter 6, fig:gib-standard-or-actual. One bag while the salt dissolves: the number of the table stays, the other one climbs to zero."""

import math

from _p3_06 import BIG, FREE, GREY, STOCK, T25, R, page, say, signed, tint

from chb.figlib import FULL, figure

H = 2.8
STANDARD = -6.72                                                     # kJ/mol
ROWS = ((0.001, "the first grains"), (0.01, ""), (0.1, ""), (1, "as in the standard state"), (None, "crystals are left over"))


def actual(conc):
    """kJ/mol with conc mol of each ion in a litre, for ions that do not notice each other."""
    return 0.0 if conc is None else STANDARD + 2 * R * T25 * math.log(conc) / 1000


assert [round(actual(r[0]), 1) for r in ROWS] == [-41.0, -29.6, -18.1, -6.7, 0.0]


@figure("p3-06-standard-or-actual", size=(FULL, H), kind="graph",
        alt="A table with bars. Columns: moles of each ion in a litre, the standard value, which is minus 6.7 kilojoules in each row, and the value at that moment: minus 41.0 at 0.001, minus 29.6 at 0.01, "
            "minus 18.1 at 0.1, minus 6.7 at 1, and zero when crystals are left over.")
def climbs(c):
    page(c, FULL, H)
    say(c, 0.1, 6.55, "ions in the water, mol/L", pos="right", gap=0)
    say(c, 5.6, 6.55, r"$\Delta G^\circ$, kJ", GREY)
    say(c, 9.6, 6.55, r"$\Delta G$ at this moment, kJ", FREE)
    c.segment((0, 6.1), (BIG, 6.1), color=STOCK, width=0.9)
    x0, k = 12.9, 0.128
    c.segment((x0, 6.0), (x0, 0.45), color=STOCK, width=0.9)
    say(c, x0, 0.4, "0", pos="below", gap=1)
    for i, (conc, words) in enumerate(ROWS):
        y = 5.5 - 1.05 * i
        say(c, 1.0, y, f"{conc:g}" if conc else "full", pos="left", gap=0)
        say(c, 1.25, y, words, "mutedtext", "right", gap=0, size="footnotesize")
        say(c, 5.6, y, f"${signed(STANDARD)}$", GREY)
        g = actual(conc)
        if g:
            c.polygon([(x0 + g * k, y - 0.3), (x0, y - 0.3), (x0, y + 0.3), (x0 + g * k, y + 0.3)], fill=tint(FREE, 0.5), color=FREE, width=0.9)
        say(c, x0 + g * k, y, f"${signed(g)}$", FREE, "left", gap=3)

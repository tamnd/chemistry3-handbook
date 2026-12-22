"""S13, Chapter 11, fig:fam-hydrogen-three-places. Three places that people give to hydrogen, each with its reason."""

from _s13 import page
from _s13_11 import GAS, SALT, SOFT, tint

from chb.figlib import FULL, figure

FIXED = {("Li", 0, 1): SOFT, ("Na", 0, 2): SOFT, ("F", 3, 1): SALT, ("Cl", 3, 2): SALT, ("He", 4, 0): GAS, ("Ne", 4, 1): GAS, ("Ar", 4, 2): GAS}
PLACES = ((0, "over group 1", "one outer electron"), (3, "over group 17", "one short of a full shell"), (1.5, "by itself", "no family fits"))


@figure("s13-11-hydrogen-three-places", size=(FULL, 2.0), kind="periodic-table",
        alt="Three small tables with only groups 1, 17 and 18 and three rows. In the first, hydrogen stands over lithium, because it has one outer electron. In the second it stands over fluorine, because it is one "
            "short of a full shell. In the third it stands by itself between the columns, because no family fits.")
def three(c):
    page(c, FULL, 2.0)
    s = 0.76
    for k, (col, words, why) in enumerate(PLACES):
        x0 = 0.4 + 4.45 * k
        for (sym, i, j), colour in FIXED.items():
            x, y = x0 + s * i, 3.9 - s * j
            c.path([(x, y), (x + s, y), (x + s, y + s), (x, y + s)], closed=True, color="muted", width=0.7, fill=tint(colour, 0.75))
            c.label((x + s / 2, y + s / 2), rf"\mathrm{{{sym}}}", pos="center", size="footnotesize")
        x, y = x0 + s * col, 3.9
        c.path([(x, y), (x + s, y), (x + s, y + s), (x, y + s)], closed=True, color="#B91C1C", width=1.8, fill="white")
        c.label((x + s / 2, y + s / 2), r"\mathrm{H}", pos="center")
        c.text((x0 + 2.5 * s, 1.7), words, pos="center")
        c.text((x0 + 2.5 * s, 1.2), why, pos="center", size="footnotesize", color="mutedtext")

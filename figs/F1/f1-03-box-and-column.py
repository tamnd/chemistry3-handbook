"""F1, Chapter 3, fig:bal-box-and-column. Two N2 and seven H2, after one run and after two runs of N2 + 3 H2 -> 2 NH3."""

from collections import Counter

from _f1_03 import GREEN, check

from chb.figlib import FULL, figure
from chb.figlib import chem as ch

COLOURS = "real"   # dark mode of the site keeps them
NAMES = ("N2", "H2", "NH3")
NU = check(NAMES, (-1, -3, 2), ("N", "H"))
STATES = [tuple(a + k * n for a, n in zip((2, 7, 0), NU, strict=True)) for k in range(3)]
assert STATES == [(2, 7, 0), (1, 4, 2), (0, 1, 4)]


@figure("f1-03-box-and-column", size=(FULL, 2.7), kind="particles",
        alt="Three boxes. First: two nitrogen and seven hydrogen molecules. After one run: one nitrogen, four hydrogen and two ammonia. After two runs: one hydrogen "
            "and four ammonia molecules. The columns 2 7 0, 1 4 2 and 0 1 4 stand under them.")
def box_and_column(c):
    spots = ((1.0, 5.2), (2.65, 5.0), (4.3, 5.2), (0.95, 3.2), (2.6, 3.35), (4.25, 3.1), (1.0, 1.2), (2.65, 1.35), (4.3, 1.1))
    for k, state in enumerate(STATES):
        x = 7.6 * k
        mols = [m for m, n in zip(NAMES, state, strict=True) for _ in range(n)]
        total = Counter()
        for m in mols:
            total.update(ch.atoms_of(m))
        assert total == {"N": 4, "H": 14}
        c.polygon([(x, 0.2), (x + 5.2, 0.2), (x + 5.2, 6.0), (x, 6.0)], fill="white", color="muted", width=1.0)
        for (dx, dy), m in zip(spots, mols, strict=False):
            ch.molecule(c, (x + dx, dy), m, r=0.42)
        c.text((x + 2.6, 6.5), ("at the start", "after one run", "after two runs")[k], pos="center")
        c.label((x + 2.6, -0.5), "({},\\ {},\\ {})".format(*state), pos="center")
        if k < 2:
            c.arrow((x + 5.5, 3.1), (x + 7.3, 3.1), color=GREEN, width=1.5)
            c.label((x + 6.4, 3.6), r"+\,\nu", pos="center", color=GREEN)
    c.view(-0.3, 20.7, -1.0, 7.0)

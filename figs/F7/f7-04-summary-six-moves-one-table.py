"""F7, Chapter 4, fig:mtb-summary. The table of ammonia with its classes on the left and its subgroups on the right."""

import itertools

from _f7 import page
from _f7_04 import DARK, PAPER, SIX, TEX, back, colour, grid, product, soft, square, then

from chb.figlib import FULL, figure


def strip(c, x, y, names, cell=0.52):
    """A box with the names of some moves in it, with its left end at x."""
    square(c, (x, y - 0.27), (x + cell * len(names) + 0.16, y + 0.27), color=DARK, fill=PAPER, width=0.9)
    for k, n in enumerate(names):
        c.label((x + 0.08 + cell * (k + 0.5), y), TEX[n], pos="center", color=colour(n), size="small")


@figure("f7-04-summary-six-moves-one-table", size=(FULL, 2.4), kind="drawing",
        alt="In the middle the table of the six moves of ammonia with its thirty-six boxes. On the left the three classes: only E, the two turns, the three mirrors. On the right the six subgroups: only E, E with each one of the three mirrors, E with the two turns, and all six.")
def one_table(c):
    page(c, FULL, 2.4)
    sets = []
    for r in SIX:
        s = tuple(q for q in SIX if q in {then(then(p, r), back(p)) for p in SIX})
        if s not in sets:
            sets.append(s)
    small = [s for n in range(1, 7) for s in itertools.combinations(SIX, n) if "E" in s and all(then(q, r) in s for q in s for r in s)]
    assert len(sets) == 3 and len(small) == 6
    for x, words in ((1.2, "classes"), (6.05, "table"), (11.4, "subgroups")):
        c.text((x, 5.7), words, tick=True)
    grid(c, 3.6, 5.3, SIX, product(SIX), 0.7, shade=lambda i, j, n: soft(n), size="small")
    for y, s in zip((4.2, 3.0, 1.8), sets, strict=True):
        strip(c, 0.4, y, s)
    for k, s in enumerate(small):
        strip(c, 9.75, 4.75 - 0.8 * k, s)

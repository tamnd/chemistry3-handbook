"""P6, Chapter 13, fig:nei-ring-all. The 16 ways of a ring of four squares by their energy."""

import itertools

from _p6_13 import ENERGY, FULL, GREY, MANY, loop, page, words
from chb.figlib import figure


@figure("p6-13-ring-of-four-all-16", size=(FULL, 2.75), kind="drawing",
        alt="The 16 ways of a ring of four squares in three groups. Energy plus 4: two ways that take turns, with four breaks. "
            "Energy 0: twelve ways with two breaks. Energy minus 4: all dark and all light, with no break.")
def f(c):
    page(c, FULL, 2.75)
    found = {}
    for s in itertools.product((1, -1), repeat=4):
        n = sum(s[i] != s[i - 1] for i in range(4))
        found.setdefault(n, []).append(s)
    assert {n: len(v) for n, v in found.items()} == {0: 2, 2: 12, 4: 2}
    rows = ((6.15, r"$+4\,\varepsilon_\mathrm{n}$", found[4]), (4.35, "0", found[2][:6]), (2.75, "", found[2][6:]),
            (0.95, r"$-4\,\varepsilon_\mathrm{n}$", found[0]))
    for y, name, lot in rows:
        if name:
            words(c, 1.35, y if name != "0" else 3.55, name, pos="left", color=ENERGY)
        for i, s in enumerate(lot):
            loop(c, 2.55 + 1.62 * i, y, s)
    for y in (5.25, 1.85):
        c.segment((0.3, y), (13.1, y), color=GREY, width=0.4)
    for y, s in ((6.15, "2 ways, 4 breaks"), (0.95, "2 ways, no break")):
        words(c, 6.0, y, s, pos="right", color=MANY)
    words(c, 13.0, 3.55, "12 ways", pos="left", color=MANY)

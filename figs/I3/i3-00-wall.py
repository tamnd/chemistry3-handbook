"""I3, back matter: fifty complexes as small cards, sorted by the group of the metal and the total of the covalent count. fig:i3-wall-of-cards.

The cards come from data/I3/fifty-complexes. The number on a card is the number of its row in the table of the page.
"""

from collections import defaultdict

from _i3 import EDGE, GIFT, SOFT, page, say
from _i3_numbers import table
from chb.figlib import FULL, figure, tint

GROUPS = ("Ti Zr", "V Ta", "Cr Mo W", "Mn Re", "Fe Ru Os", "Co Rh Ir", "Ni Pd Pt", "Cu")


@figure("i3-00-wall-of-cards", size=(FULL, 3.5), aspect="auto", kind="graph",
        alt="Fifty small cards with numbers. To the right the group of the metal from 4 to 11, upwards the total of the count from 12 to 21. Thirty-one cards stand in the row of 18, most "
            "of them in groups 6 to 9. Below it at 16 stand flat squares of groups 9 and 10 and some others, and at 12 and 14 mostly metals with few d electrons. "
            "Above it stand four cards: 19 for cobaltocene, 20 for two complexes of nickel and 21 for one of copper.")
def wall(c):
    page(c, FULL, 3.5)
    rows = table("complexes.csv")
    assert len(rows) == 50
    x = lambda g: 2.0 + 1.5 * (g - 4)
    step = 0.62
    y = lambda n: 1.45 + step * (n - 12) + (0.5 if n > 18 else 0.25 if n == 18 else 0)
    c.rounded_rect(1.2, y(18) - 0.5, 13.3, y(18) + 0.5, 0.05, color=None, fill=tint(GIFT, 0.86))
    for n in range(12, 22):
        if n != 18:
            c.segment((1.2, y(n)), (13.3, y(n)), color=SOFT, width=0.5)
        say(c, 1.0, y(n), rf"\textbf{{{n}}}" if n == 18 else f"${n}$", pos="left")
    for g in range(4, 12):
        say(c, x(g), 0.85, f"${g}$")
        say(c, x(g), 0.35, GROUPS[g - 4], size="small", color="mutedtext")
    say(c, 0.1, 0.85, "group", pos="right", size="small")
    say(c, 0.1, y(21) + 0.6, "total of the covalent count", pos="right", size="small")
    cells = defaultdict(list)
    for r in rows:
        cells[int(r["group"]), int(r["total_covalent"])].append(r)
    for (g, n), some in cells.items():
        lines = [some[k:k + 4] for k in range(0, len(some), 4)]
        for j, line in enumerate(lines):
            for k, r in enumerate(line):
                px = x(g) + 0.35 * (k - (len(line) - 1) / 2)
                py = y(n) + 0.45 * ((len(lines) - 1) / 2 - j)
                carbonyl = "CO" in r["formula"]
                c.rounded_rect(px - 0.155, py - 0.19, px + 0.155, py + 0.19, 0.04, color=GIFT if carbonyl else EDGE, width=0.7, fill=tint(GIFT, 0.55) if carbonyl else "white")
                say(c, px, py, r["number"], size="small")
    for px, tone, edge, words in ((5.6, tint(GIFT, 0.55), GIFT, "with carbon monoxide"), (9.9, "white", EDGE, "without it")):
        c.rounded_rect(px, y(21) + 0.41, px + 0.31, y(21) + 0.79, 0.04, color=edge, width=0.7, fill=tone)
        say(c, px + 0.45, y(21) + 0.6, words, pos="right", size="small")

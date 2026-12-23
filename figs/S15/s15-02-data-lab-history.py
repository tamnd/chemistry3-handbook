"""S15, Chapter 2, fig:doz-data-lab-history. The seven late values without their years, for the lab on paper."""

from _s15 import TWO, page
from _s15_02_history import LATE, NOW

from chb.figlib import FULL, figure

A, B = 6.022140, 6.022143
LETTERS = dict(zip("ABCDEFG", (2011, 1998, 2014, 2006, 2015, 2010, 2002), strict=True))
assert sorted(LETTERS.values()) == sorted(LATE)


@figure("s15-02-data-lab-history", size=(FULL, 2.7), kind="graph",
        alt="Seven dots with bars, named A to G, on a scale from 6.022140 to 6.022143. A dashed line stands at the number of today, 6.02214076. "
            "The bars of A, E and G cross the line. Those of B, C, D and F lie to the right of it. G has the longest bar and C the shortest.")
def dots(c):
    page(c, FULL, 2.7)
    x0, w, y0, y1 = 0.9, 9.6, 1.35, 6.7

    def at(v):
        return x0 + w * (v - A) / (B - A)
    c.rounded_rect(x0, y0, x0 + w, y1, 0.02, color="muted", width=0.7, fill="white")
    for k in range(7):
        v = A + 5e-7 * k
        c.segment((at(v), y0), (at(v), y0 - 0.1), width=0.7)
        if k % 2 == 0:
            c.text((at(v), y0 - 0.38), f"{v:.6f}", pos="center", size="small")
            c.segment((at(v), y0), (at(v), y1), color="muted", width=0.35)
    c.segment((at(NOW), y0), (at(NOW), y1), width=1.1, dash="dashed")
    for k, (letter, year) in enumerate(LETTERS.items()):
        v, u = LATE[year]
        y = y1 - 0.5 - 0.73 * k
        c.text((x0 - 0.35, y), letter, pos="center")
        c.segment((at(v - u), y), (at(v + u), y), color=TWO, width=2.0)
        for s in (-u, u):
            c.segment((at(v + s), y - 0.1), (at(v + s), y + 0.1), color=TWO, width=1.0)
        c.circle((at(v), y), 0.1, color=TWO, fill=TWO, width=0.4)
        c.segment((11.6, y - 0.24), (13.2, y - 0.24), color="muted", width=0.8, dash="dotted")
    c.text((12.4, 6.95 - 0.1), r"\strut year?", pos="center")
    c.label((x0 + w / 2, 0.35), r"\text{number of things in a mole, in units of}\ 10^{23}", pos="center")

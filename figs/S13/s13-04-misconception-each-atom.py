"""S13, Chapter 4, fig:iso-misconception-each-atom. A wrong picture of chlorine, and a right one."""

from _s13 import page
from _s13_04 import HEAVY, LIGHT, atom, places_of

from chb.figlib import FULL, figure


@figure("s13-04-misconception-each-atom", size=(FULL, 2.4), kind="particles",
        alt="Two boxes with 20 atoms of chlorine. In the wrong one all atoms are alike and each has 35.45 written on it. In the right one 15 atoms have 35 and 5 have 37.")
def boxes(c):
    page(c, FULL, 2.4)
    heavy = places_of(20, 5)
    for x0, words, right in ((0.5, "wrong: twenty atoms of 35.45", False), (7.0, "right: two kinds, and the mean is near 35.45", True)):
        c.rounded_rect(x0, 1.0, x0 + 5.95, 5.8, 0.12, color="muted", width=1.0)
        for k in range(20):
            x, y = x0 + 0.62 + 1.18 * (k % 5), 1.6 + 1.2 * (k // 5)
            if right:
                atom(c, x, y, 0.42, HEAVY if k in heavy else LIGHT, 37 if k in heavy else 35)
            else:
                atom(c, x, y, 0.42, "#BE123C", "35.45")
        c.text((x0 + 2.97, 0.45), words, pos="center")
    c.segment((0.5, 1.0), (6.45, 5.8), color="#BE123C", width=1.2)

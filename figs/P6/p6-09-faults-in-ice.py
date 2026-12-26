"""P6, Chapter 9, fig:lef-faults. Four faults: a line with two or none, an oxygen atom with three or one."""

from _p6_09 import FULL, GREY, MANY, STORE, elements, page, water_sheet, words
from chb.figlib import figure

COLOURS = "real"


@figure("p6-09-faults-in-ice", size=(FULL, 2.2), kind="drawing",
        alt="Four small pictures. A line between two oxygen atoms with two hydrogen atoms. A line with none. An oxygen atom with three "
            "near hydrogen atoms and one far one. An oxygen atom with one near hydrogen atom and three far ones. The first two break "
            "rule 1, the last two break rule 2.")
def f(c):
    page(c, FULL, 2.2)
    a = 2.0
    for x, n, s in ((1.75, 2, "two on a line"), (5.05, 0, "none on a line")):
        p, q, y = x - a / 2, x + a / 2, 3.1
        c.segment((p, y), (q, y), color=GREY, width=0.9, dash="dashed")
        if n:
            for e, k in ((p, 1), (q, -1)):
                c.segment((e, y), (e + 0.35 * a * k, y), width=2.0)
                elements.atom(c, (e + 0.35 * a * k, y), "H", r=0.16, show="none")
        for e in (p, q):
            elements.atom(c, (e, y), "O", r=0.28, show="none")
        words(c, x, 4.95, s, color=MANY)
    far = {"R": (0, 1, "L"), "L": (0, -1, "R"), "U": (-1, 0, "D"), "D": (1, 0, "U")}
    for x, near, s in ((8.4, "RLU", "three near"), (11.75, "R", "one near")):
        water_sheet(c, x, 3.1, {(0, 0, m) if m in near else far[m] for m in "RLUD"}, 1, 1, 1.55, big=0.28, small=0.16, reach=0.88)
        words(c, x, 4.95, s, color=MANY)
    c.segment((6.75, 0.3), (6.75, 5.3), color=GREY, width=0.5)
    words(c, 3.4, 0.55, "against rule 1", color=STORE)
    words(c, 10.1, 0.55, "against rule 2", color=STORE)

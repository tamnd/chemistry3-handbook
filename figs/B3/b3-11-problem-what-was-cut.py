"""B3, Chapter 11, fig:gtl-problem-ladder. The pieces of a thread of 5000 pairs after a cut with P, with Q and with both, and three maps. Invented for this page."""

import math

from _b3 import DNA, GREY, note, page, tint
from _b3_01 import panel, words
from chb.figlib import FULL, figure

P, Q = "#B45309", "#7C3AED"
TRUE = {"P": 3000, "Q": 4000}
MAPS = ({"P": 2000, "Q": 4000}, {"P": 3000, "Q": 4000}, {"P": 2000, "Q": 1000})


def pieces(*cuts):
    c = [0, *sorted(cuts), 5000]
    return sorted(b - a for a, b in zip(c, c[1:], strict=False))


assert pieces(3000) == [2000, 3000] and pieces(4000) == [1000, 4000] and pieces(3000, 4000) == [1000, 1000, 3000]
assert [pieces(*m.values()) == [1000, 1000, 3000] for m in MAPS] == [False, True, True]


@figure("b3-11-problem-what-was-cut", size=(FULL, 2.4), aspect="auto", kind="graph",
        alt="A ladder with three lanes. Enzyme P: stripes at 3000 and 2000 pairs. Enzyme Q: 4000 and 1000. Both: 3000 and a darker stripe at 1000. Three maps of a thread of 5000 pairs. Map 1: P at 2000 and Q at 4000. Map 2: P at 3000 and Q at 4000. Map 3: Q at 1000 and P at 2000.")
def ladder(c):
    page(c, FULL, 2.4)
    def at(n):
        return 0.75 + 4.3 * math.log(n / 800) / math.log(5000 / 800)
    c.polygon([(1.4, 0.45), (5.9, 0.45), (5.9, 5.25), (1.4, 5.25)], fill="#F3F4F6", color=GREY, width=0.8)
    for n in (1000, 2000, 3000, 4000):
        c.segment((1.28, at(n)), (1.4, at(n)), color=GREY, width=0.8)
        words(c, 1.2, at(n), str(n), "left", "mutedtext")
    words(c, 0.1, 5.65, "pairs", "right", "mutedtext")
    for k, (name, cuts) in enumerate((("P", (3000,)), ("Q", (4000,)), ("P and Q", (3000, 4000)))):
        x = 2.25 + 1.45 * k
        words(c, x, 5.65, name)
        size = pieces(*cuts)
        for n in set(size):
            two = size.count(n) > 1
            c.rounded_rect(x - 0.5, at(n) - 0.09, x + 0.5, at(n) + 0.09, 0.05, fill=DNA if two else tint(DNA, 0.5), color=None)
    for k, m in enumerate(MAPS):
        y = 4.45 - 1.5 * k
        words(c, 6.6, y, str(k + 1))
        c.segment((7.2, y), (12.95, y), color=DNA, width=4.0)
        for n, t in ((0, "0"), (5000, "5000")):
            words(c, 7.2 + 5.75 * n / 5000, y - 0.42, t, colour="mutedtext")
        for name, n in m.items():
            x = 7.2 + 5.75 * n / 5000
            ink = P if name == "P" else Q
            c.segment((x, y - 0.25), (x, y + 0.3), color=ink, width=2.4)
            words(c, x, y + 0.58, name, colour=ink)
            words(c, x, y - 0.42, str(n), colour="mutedtext")
    note(c, 13.35, 0.25)

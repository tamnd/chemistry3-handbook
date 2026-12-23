"""A2, Chapter 4, fig:frg-branch-breaks. What one cut takes away: hexane against 2-methylbutane, both measured."""

from _a2_04 import FULL, GREY, LOST, MASS, Sheet, cut, figure, page, put, record, tex, words

NAMES = {15: "CH3", 29: "C2H5", 43: "C3H7", 57: "C4H9"}


@figure("a2-04-branch-breaks", size=(FULL, 3.4), aspect="auto", kind="spectrum",
        alt="Two charts, one above the other, with the mass of what left on the axis from 10 to 62. Hexane: a loss of 15 has 6, 29 has 100, "
            "43 has 59 and 57 has 34. 2-Methylbutane: a loss of 15 has 67, 29 has 100 and 43 has 29. The bar for the loss of 15 is in "
            "colour in both. At the right stand the two formulas with dashed cuts through their bonds.")
def branch(c):
    page(c, FULL, 3.4)
    for y0, name, whole, title, losses in ((5.1, "N_HEXANE", 86, "hexane, a straight chain", (15, 29, 43, 57)),
                                           (1.25, "2_METHYLBUTANE", 72, "2-methylbutane, a branch", (15, 29, 43))):
        high = {round(m): h for m, h in record(name)}
        low = y0 < 3
        s = Sheet(c, (0.3, 8.3, y0, y0 + 2.4), 8, 64, "mass", (15, 29, 43, 57), "mass of what left, in u" if low else "", MASS, mark=False)
        for d in losses:
            h = high[whole - d]
            s.bar(d, h / 100, colour=LOST if d == 15 else GREY, width=5)
            words(c, s.x(d), s.y(h / 100) + 0.25, f"{h:.0f}", colour=LOST if d == 15 else "ink")
            words(c, s.x(d) + 0.62, y0 + 0.25, tex(NAMES[d]), colour="mutedtext")
        words(c, 6.6, y0 + 2.55, title)
        if low:
            d = put(c, "2-methylbutane", 10.9, y0 + 1.3, 1.0)
            for a, b, t in ((3, 4, 15), (3, 5, 15), (2, 3, 29), (1, 2, 15)):
                p, q = cut(c, d.atom(a), d.atom(b), 0.3, LOST if a == 3 else GREY)
        else:
            d = put(c, "hexane", 10.9, y0 + 1.3, 0.85)
            for a in range(1, 6):
                cut(c, d.atom(a), d.atom(a + 1), 0.3, LOST if a in (1, 5) else GREY)

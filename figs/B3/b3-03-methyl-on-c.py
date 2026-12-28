"""B3, Chapter 3, fig:pkg-methyl-on-c. The pair of G with a C that bears a methyl group on C5, and T with its own methyl group at the same atom of the ring."""

from _b3 import DNA, WRONG, page, tint
from _b3_01 import panel, words
from _b3_02 import SOFT, base, bond, dots, frame, group
from chb.figlib import FULL, figure


@figure("b3-03-methyl-on-c", size=(FULL, 2.4), aspect="auto", kind="structure",
        alt="Left: G and C side by side with three dotted hydrogen bonds. At the upper edge of C a red group CH3 stands on the carbon C5 and looks into the wide groove. Right: T with a red CH3 on the same carbon of its ring.")
def methyl(c):
    page(c, FULL, 2.4)
    s, y = 0.49, 2.85
    panel(c, 0.1, 0.1, 7.7, 5.95, pale=0.97)
    panel(c, 7.85, 0.1, 13.35, 5.95, pale=0.97)
    words(c, 3.9, 0.55, "G with the marked C")
    words(c, 10.6, 0.55, "T")
    for x in (3.9, 10.6):
        words(c, x, 5.55, "wide groove", colour="mutedtext")
    g = base(c, "G", frame((3.9, y), s), tint(DNA, 0.88))
    m = base(c, "C", frame((3.9, y), s, True), tint(SOFT, 0.85))
    for a, b in (("HN1", "N3"), ("HN2", "O2")):
        dots(c, g[a], m[b], a=0.13, b=0.15)
    dots(c, m["HN4"], g["O6"], a=0.13, b=0.15)
    place = frame((3.9, y), s, True)
    p = place((2.42, 4.90))
    bond(c, m["C5"], p, 0, 0.18, WRONG, 1.8)
    group(c, p, "CH3", colour=WRONG)
    put = frame((8.85, y), s, True)
    t = base(c, "T", put, tint(SOFT, 0.85))
    bond(c, t["C5"], t["C7"], 0, 0.18, WRONG, 1.8)
    c.circle((t["C7"][0] + 0.2, t["C7"][1]), 0.32, fill=tint("#6B7280", 0.97), color=None)
    group(c, t["C7"], "CH3", colour=WRONG)
    for at in (m, t):
        words(c, at["C5"][0] + 0.45, at["C5"][1] + 0.14, "C5", colour="mutedtext", size="footnotesize")

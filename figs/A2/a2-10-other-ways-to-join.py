"""A2, Chapter 10, fig:crs-other-ways. The two whole molecules of the four cards, and one way that gives two molecules."""

from _a2_10 import FULL, GREY, OUT, PROTON, STRUT, WRONG, drawn, figure, jump, page, tag

A, O, L, E = r"CH$_2$=CH", "C-OH", r"CH$_2$-CH$_2$", r"CH=C(CH$_3$)$_2$"


def chain(c, x, y, names, out=False):
    ink = OUT if out else "ink"
    for k, (words, w) in enumerate(names):
        c.rounded_rect(x, y - 0.33, x + w, y + 0.33, 0.06, color=ink, width=0.7, fill="white")
        c.text((x + w / 2, y), STRUT + words, size="footnotesize", color="mutedtext" if out else "ink")
        if k < len(names) - 1:
            c.segment((x + w, y), (x + w + 0.22, y), color=ink if out else WRONG, width=1.8)
        x += w + 0.22


@figure("a2-10-other-ways-to-join", size=(FULL, 3.55), aspect="auto", kind="structure",
        alt="Three rows. Row 1: the cards in the order CH2=CH, C-OH, CH2-CH2, CH=C(CH3)2, and the skeleton of linalool. Row 2: the order CH2=CH, CH2-CH2, "
            "C-OH, CH=C(CH3)2, and the skeleton of 2,4-dimethylocta-2,7-dien-4-ol, with a dashed arrow from the CH3 i to A. "
            "Row 3: two pairs of cards and two small molecules, 4-methylpenta-1,3-diene and 1-methylcyclopropan-1-ol, struck out.")
def ways(c):
    page(c, FULL, 3.55)
    for y in (6.05, 3.0):
        c.segment((0.1, y), (13.36, y), color=GREY, width=0.5)
    a, o, m, e = (A, 1.4), (O, 1.1), (L, 1.6), (E, 2.15)
    for y, words in ((7.55, (a, o, m, e)), (4.6, (a, m, o, e))):
        chain(c, 0.1, y, words)
    drawn(c, "linalool", 10.65, 7.5, 0.94)
    d = drawn(c, "2-4-dimethylocta-2-7-dien-4-ol", 10.65, 4.7, 0.94)
    jump(c, d, 6, 10, "HMBC", -1.15, (0.15, 0.18))
    tag(c, d, 6, "i", 200, 0.28, PROTON)
    tag(c, d, 10, "A", 80, 0.3)
    c.text((3.55, 3.55), STRUT + "i to A: five bonds, and a tall spot", color=WRONG)
    chain(c, 0.1, 1.6, (a, e), out=True)
    chain(c, 4.35, 1.6, (o, m), out=True)
    for name, x in (("4-methylpenta-1-3-diene", 9.7), ("1-methylcyclopropan-1-ol", 12.4)):
        drawn(c, name, x, 1.6, 0.8, color="muted")
    c.segment((8.0, 0.65), (13.2, 2.55), color=OUT, width=1.4)
    c.text((3.55, 0.6), STRUT + "two molecules, neither with 154 u", color="mutedtext")
    c.text((4.11, 1.6), STRUT + "+", color="mutedtext")

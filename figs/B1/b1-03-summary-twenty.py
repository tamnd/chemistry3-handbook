"""B1, Chapter 3, fig:ami-summary. The twenty on one card."""

from _b1 import GROUPS, SAY, STRUT, badge, page, tint
from _b1_03 import ORDER, bar
from _b1_numbers import GROUP, LETTER

from chb.figlib import FULL, figure

SECOND = {"His": "plus", "Tyr": "oily", "Cys": "oily", "Trp": "polar"}


@figure("b1-03-summary-twenty", size=(FULL, 2.55), kind="drawing",
        alt="A card with the twenty amino acids in groups. Oily: Ala A, Pro P, Val V, Leu L, Ile I, Met M, Phe F, Trp W. Polar: Ser S, Thr T, Asn N, "
            "Gln Q, Cys C, Tyr Y, His H. Positive: Lys K, Arg R. Negative: Asp D, Glu E. And glycine, Gly G. Histidine, tyrosine, cysteine and "
            "tryptophan have the mark of a second group.")
def draw(c):
    page(c, FULL, 2.55)
    rows = (("oily", 0), ("polar", 1), ("plus", 2), ("minus", 2), ("none", 2))
    start = {"oily": 0.25, "polar": 0.25, "plus": 0.25, "minus": 4.6, "none": 8.95}
    seen = 0
    for kind, row in rows:
        names = [n for n in ORDER if GROUP[n] == kind]
        x, y = start[kind], 4.5 - 2.1 * row
        if kind != "none":
            badge(c, kind, x + 0.2, y + 1.35, 0.18)
            c.text((x + 0.4, y + 1.35), STRUT + SAY[kind], pos="right", color=GROUPS[kind], gap=3)
        else:
            c.text((x, y + 1.35), STRUT + "without a group", pos="right", color=GROUPS[kind], gap=2)
        for j, n in enumerate(names):
            u = x + 1.62 * j
            seen += 1
            bar(c, u, y, 1.5, 1.0, GROUPS[kind], tint(GROUPS[kind], 0.88), 0.9)
            c.text((u + 0.75, y + 0.5), rf"{STRUT}\large {n}, {LETTER[n]}")
            if n in SECOND:
                badge(c, SECOND[n], u + 1.5, y + 1.0, 0.17)
    assert seen == 20

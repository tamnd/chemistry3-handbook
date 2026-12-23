"""O1, Chapter 10, fig:alk-cation-chooser. Three alkenes and the two cations of each: the still picture of the moving figure."""

import math

from _o1_10 import GREY, HIGH, LOW, bones, page, words

from chb.figlib import FULL, figure

H = 3.25
S, C = math.sin(math.radians(60)), 0.5
# corners, double bond (a, b), other bonds; the alkyl groups on each end follow from the bonds
THREE = [("propene", [(0, 0), (S, C), (2 * S, 0)], (1, 2), [(0, 1)]),
         ("2-methylpropene", [(0, 0), (S, C), (2 * S, 0), (S, C + 1)], (1, 2), [(0, 1), (1, 3)]),
         ("2-methylbut-2-ene", [(0, 0), (S, C), (2 * S, 0), (S, C + 1), (3 * S, C)], (1, 2), [(0, 1), (1, 3), (2, 4)])]
RANK = {1: "primary", 2: "secondary", 3: "tertiary"}


def groups(k, pair, bonds):
    """Alkyl groups at the carbon atom k when it has the plus sign: its neighbours, the old partner too."""
    return 1 + sum(k in b for b in bonds)


@figure("o1-10-cation-chooser", size=(FULL, H), kind="drawing",
        alt="A table with three rows. Propene gives a secondary cation when the proton goes to the end and a primary cation when it goes to the middle. "
            "2-Methylpropene gives a tertiary or a primary cation. 2-Methylbut-2-ene gives a tertiary or a secondary cation.")
def chooser(c):
    page(c, FULL, H)
    words(c, 2.0, 7.75, "the alkene", GREY)
    words(c, 6.5, 7.75, "the proton goes to \\textit{b}", GREY)
    words(c, 11.2, 7.75, "the proton goes to \\textit{a}", GREY)
    want = []
    for k, (name, pts, (a, b), bonds) in enumerate(THREE):
        y = 6.45 - 2.55 * k
        if k:
            c.segment((0.1, y + 1.15), (13.3, y + 1.15), color="light", width=0.6)
        at = bones(c, 1.3, y - 0.35, pts, [(a, b, 2), *bonds])
        words(c, at[a][0] - 0.05, at[a][1] - 0.33, r"\textit{a}", GREY)
        words(c, at[b][0] + 0.02, at[b][1] - 0.32, r"\textit{b}", GREY)
        words(c, 2.0, y - 1.06, name)
        for x, plus in ((5.6, a), (10.3, b)):
            n = groups(plus, (a, b), bonds)
            want.append(RANK[n])
            bones(c, x, y - 0.35, pts, [(a, b), *bonds], plus=plus)
            words(c, x + 0.75, y - 1.06, RANK[n], LOW if plus == a else HIGH)
    assert want == ["secondary", "primary", "tertiary", "primary", "tertiary", "secondary"]

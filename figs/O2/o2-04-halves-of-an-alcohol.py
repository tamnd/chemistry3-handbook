"""O2, Chapter 4, fig:gri-halves. Three alcohols, three cuts each, and the pairs of halves; a pair that destroys itself has a cross.

The list is closed. Left out: 2-methylbutan-2-ol, 3-methylpentan-3-ol, 3-ethylpentan-3-ol. Ask the safety reader before you add an alcohol, a giver or a partner.
"""

from _o2 import cross, page
from _o2_04 import cut, disc, field, giver, halo, plus, say, sk

from chb.figlib import FULL, figure

H = 3.6
ALCOHOLS = (
    ("pentan-2-ol", 0.62, 4, (), ((4, 5, "1", -1), (3, 4, "2", 1), (4, 7, "3", -1)),
     (("butanal", "methylmagnesium-bromide", True), ("ethanal", "propylmagnesium-bromide", True), ("pentan-2-one", "mild hydride", True))),
    ("3-methylhexan-3-ol", 0.62, 4, (), ((4, 5, "1", -1), (4, 7, "2", 1), (3, 4, "3", 1)),
     (("hexan-3-one", "methylmagnesium-bromide", True), ("pentan-2-one", "ethylmagnesium-bromide", True), ("butan-2-one", "propylmagnesium-bromide", True))),
    ("butane-1-3-diol", 0.62, 2, (), ((1, 2, "1", 1), (2, 4, "2", 1), (2, 7, "3", -1)),
     (("3-hydroxypropanal", "methylmagnesium-bromide", False), ("ethanal", "2-hydroxyethylmagnesium-bromide", False), ("4-hydroxybutan-2-one", "mild hydride", True))))


@figure("o2-04-halves-of-an-alcohol", size=(FULL, H), kind="drawing",
        alt="Three columns. At the top of each stands an alcohol with three numbered dotted lines beside its OH group, and below are the three pairs of halves. Pentan-2-ol: butanal and "
            "methyl, ethanal and propyl, pentan-2-one and hydride. 3-Methylhexan-3-ol: hexan-3-one and methyl, pentan-2-one and ethyl, butan-2-one and propyl. Butane-1,3-diol: 3-hydroxypropanal and "
            "methyl with a cross, ethanal and a reagent with its own OH group with a cross, 4-hydroxybutan-2-one and a mild hydride.")
def halves(c):
    page(c, FULL, H)
    for k, (name, bond, centre, letters, cuts, pairs) in enumerate(ALCOHOLS):
        x0 = 0.05 + 4.48 * k
        field(c, x0, 0.05, x0 + 4.38, 9.1)
        d = sk(c, name, x0 + 2.19, 7.75, bond, h=(centre,) if any(n == 7 for a, n, *_ in cuts if name != "3-methylhexan-3-ol") else ())
        halo(c, d.atom(centre), r=0.24)
        for a, b, words, side in cuts:
            cut(c, d, a, b, long=0.27, words=words, side=side)
        say(c, x0 + 2.19, 6.35, name.replace("butane-1-3-diol", "butane-1,3-diol"), "mutedtext")
        for j, (partner, giving, good) in enumerate(pairs):
            y = 5.2 - 1.95 * j
            c.segment((x0 + 0.15, y + 0.9), (x0 + 4.23, y + 0.9), color="light", width=0.7)
            disc(c, (x0 + 0.3, y + 0.6), str(j + 1))
            sk(c, partner, x0 + 1.25, y - 0.05, 0.42)
            plus(c, x0 + 2.35, y - 0.05)
            giver(c, giving, x0 + 3.35, y - 0.05, 0.42)
            if not good:
                cross(c, x0 + 4.1, y + 0.6, 0.15)

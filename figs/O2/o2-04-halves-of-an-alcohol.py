"""O2, Chapter 4, fig:gri-halves. Three alcohols, three cuts each, and the pairs of halves; a pair that destroys itself has a cross.

The list is closed. Left out: 2-methylbutan-2-ol, 3-methylpentan-3-ol, 3-ethylpentan-3-ol. Ask the safety reader before you add an alcohol, a giver or a partner.
"""

from _o2 import cross, page
from _o2_04 import cut, disc, field, giver, halo, hydrogen, plus, rec, say, sk

from chb.figlib import FULL, figure, molecules
from chb.figlib.tikz import Canvas

H = 3.6
# Each alcohol: its height, the carbon atom with OH, the way of its hydrogen atom (1 up, -1 down, 0 none), the cuts, and the pairs of halves.
ALCOHOLS = (
    ("pentan-2-ol", 7.9, 4, -1, ((4, 5, "1", 1), (3, 4, "2", 1)),
     (("butanal", "methylmagnesium-bromide", True), ("ethanal", "propylmagnesium-bromide", True), ("pentan-2-one", "mild hydride", True))),
    ("3-methylhexan-3-ol", 7.75, 4, 0, ((4, 5, "1", -1), (4, 7, "2", 1), (3, 4, "3", 1)),
     (("hexan-3-one", "methylmagnesium-bromide", True), ("pentan-2-one", "ethylmagnesium-bromide", True), ("butan-2-one", "propylmagnesium-bromide", True))),
    ("butane-1-3-diol", 7.5, 2, 1, ((1, 2, "1", 1), (2, 4, "2", 1)),
     (("3-hydroxypropanal", "methylmagnesium-bromide", False), ("ethanal", "2-hydroxyethylmagnesium-bromide", False), ("4-hydroxybutan-2-one", "mild hydride", True))))
WIDE = {"methylmagnesium-bromide": 1.35, "ethylmagnesium-bromide": 1.4, "propylmagnesium-bromide": 1.75, "2-hydroxyethylmagnesium-bromide": 2.0, "mild hydride": 0.7}     # cm


@figure("o2-04-halves-of-an-alcohol", size=(FULL, H), kind="drawing",
        alt="Three columns. At the top of each stands an alcohol with three numbered dotted lines beside its OH group, and below are the three pairs of halves. Pentan-2-ol: butanal and "
            "methyl, ethanal and propyl, pentan-2-one and hydride. 3-Methylhexan-3-ol: hexan-3-one and methyl, pentan-2-one and ethyl, butan-2-one and propyl. Butane-1,3-diol: 3-hydroxypropanal and "
            "methyl with a cross, ethanal and a reagent with its own OH group with a cross, 4-hydroxybutan-2-one and a mild hydride.")
def halves(c):
    page(c, FULL, H)
    for k, (name, high, centre, way, cuts, pairs) in enumerate(ALCOHOLS):
        x0 = 0.05 + 4.48 * k
        field(c, x0, 0.05, x0 + 4.38, 9.1)
        d = sk(c, name, x0 + 2.19, high, 0.88)
        halo(c, d.atom(centre), r=0.22)
        if way:
            hydrogen(c, d.atom(centre), way)
        for a, b, words, side in cuts:
            cut(c, d, a, b, long=0.27, words=words, side=side, place=0.3 if (name, words) == ("3-methylhexan-3-ol", "3") else 0.5)
        say(c, x0 + 2.19, 6.3, name.replace("butane-1-3-diol", "butane-1,3-diol"), "mutedtext")
        for j, (partner, giving, good) in enumerate(pairs):
            y = 5.05 - 1.95 * j
            c.segment((x0 + 0.15, y + 0.95), (x0 + 4.23, y + 0.95), color="light", width=0.7)
            disc(c, (x0 + 0.33, y + 0.65), str(j + 1))
            b = molecules.skeletal(Canvas(), rec(partner), (0.0, 0.0), 0.42).box
            wide = b[2] - b[0]
            x = x0 + 2.19 - (wide + 0.5 + WIDE[giving]) / 2
            sk(c, partner, x + wide / 2, y - 0.15, 0.42)
            plus(c, x + wide + 0.25, y - 0.15)
            giver(c, giving, x + wide + (0.75 if "hydroxy" in giving else 0.5), y - 0.15, 0.42, left=True)
            if not good:
                cross(c, x0 + 4.1, y + 0.65, 0.15)

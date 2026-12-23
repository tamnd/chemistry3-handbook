"""O2, Chapter 4, fig:gri-cut-beside. Three cuts of pentan-2-ol beside its OH group, and the two halves of each."""

from _o2 import page
from _o2_04 import backward, cut, disc, giver, halo, plus, say, sk

from chb.figlib import FULL, figure

H = 2.75
WAYS = (("butanal", "methylmagnesium-bromide", "butanal"), ("ethanal", "propylmagnesium-bromide", "ethanal"), ("pentan-2-one", "mild hydride", "pentan-2-one"))


@figure("o2-04-cut-beside-the-oh", size=(FULL, H), kind="drawing",
        alt="Left the skeleton of pentan-2-ol with the hydrogen atom on the carbon atom that has OH. Three dotted lines with the numbers 1, 2 and 3 cut its bonds to the methyl group, to the "
            "chain of three carbon atoms, and to the hydrogen atom. Right three lines, each after an open double arrow. 1: butanal and the methyl reagent. 2: ethanal and the propyl "
            "reagent. 3: pentan-2-one and a hydride.")
def cuts(c):
    page(c, FULL, H)
    d = sk(c, "pentan-2-ol", 2.55, 3.5, 1.05, h=(4,))
    halo(c, d.atom(4), r=0.3)
    cut(c, d, 4, 5, words="1", side=-1)
    cut(c, d, 3, 4, words="2", side=1)
    cut(c, d, 4, 7, words="3", long=0.36, side=-1)
    for k, (partner, name, word) in enumerate(WAYS):
        y = 5.75 - 2.35 * k
        disc(c, (5.6, y), str(k + 1))
        backward(c, (5.95, y), 0.95)
        sk(c, partner, 8.35, y, 0.6)
        say(c, 8.35, y - 0.95, word, "mutedtext")
        plus(c, 10.15, y)
        giver(c, name, 11.75, y, 0.6)
        say(c, 11.75, y - 0.95, "a hydride" if name == "mild hydride" else name.split("mag")[0] + " reagent", "mutedtext")

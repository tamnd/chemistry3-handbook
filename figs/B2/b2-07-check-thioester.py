"""B2, Chapter 7, fig:cit-check-thioester. Three molecules with the same acetyl group."""

from _b2_07 import FULL, figure, mol, page, say

H = 1.55


@figure("b2-07-check-thioester", size=(FULL, H), kind="structure",
        alt="Three structures. A: acetyl coenzyme A, a thioester. B: methyl ethanoate, an ester. C: the ethanoate ion, acetate.")
def draw(c):
    page(c, FULL, H)
    for t, name, x, coa in (("A", "s-methyl-ethanethioate", 2.3, 5), ("B", "methyl-ethanoate", 7.0, None), ("C", "ethanoate", 11.4, None)):
        mol(c, name, x, 2.35, bond=0.85, coa=coa)
        say(c, x, 0.45, t)

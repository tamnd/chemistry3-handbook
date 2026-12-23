"""O1, Chapter 6, fig:mir-check-pairs. Six pairs of drawings: the same molecule, enantiomers or diastereomers."""

from _o1_06 import mid, page, tint, turned, words

from chb.figlib import FULL, figure, molecules

S = molecules.structure


def pairs():
    rr, ss = S("structures/2-bromo-3-chlorobutane-2r3r.yaml"), S("structures/2-bromo-3-chlorobutane-2s3s.yaml")
    rs, meso = S("structures/2-bromo-3-chlorobutane-2r3s.yaml"), S("structures/2-3-dibromobutane-meso.yaml")
    cis, trans = S("structures/1-2-dimethylcyclopropane-cis.yaml"), S("structures/1-2-dimethylcyclopropane-1r2r.yaml")
    back, r = S("structures/1-2-dimethylcyclopropane-1s2s.yaml"), S("structures/2-bromobutane-r.yaml")
    return ((rr, ss), (rr, rs), (meso, turned(meso, 180)), (cis, trans), (trans, back), (r, turned(r, flip=True)))


@figure("o1-06-check-sort-the-pairs", size=(FULL, 3.0), aspect="auto", kind="structure",
        alt="Six numbered pairs of drawings with wedges. 1: two forms of 2-bromo-3-chlorobutane. 2: two forms of 2-bromo-3-chlorobutane. 3: two drawings "
            "of 2,3-dibromobutane. 4 and 5: forms of 1,2-dimethylcyclopropane. 6: two drawings of 2-bromobutane.")
def sort(c):
    page(c, FULL, 3.0)
    for k, two in enumerate(pairs()):
        x, y = 0.1 + 4.45 * (k % 3), 4.0 - 3.8 * (k // 3)
        c.rounded_rect(x, y, x + 4.35, y + 3.5, 0.1, fill=tint("#64748B", 0.94), color=None, layer=0)
        words(c, x + 0.3, y + 3.15, rf"\textbf{{{k + 1}}}")
        for j, mol in enumerate(two):
            mid(c, mol, x + 1.17 + 2.05 * j, y + 1.55, 0.56)
    c.fixed = 0

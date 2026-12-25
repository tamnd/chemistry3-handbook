"""M1, Chapter 12, fig:rop-problem-bond. Three rings that open."""

from _m1_12 import FULL, GREY, W, figure, page, shape, words


@figure("m1-12-problem-mark-the-bond", size=(FULL, 1.25), kind="structure",
        alt="Three rings: caprolactam, a ring of seven atoms with C=O and NH; delta-valerolactone, a ring of six atoms with C=O and O; and norbornene, a ring of six carbon atoms with a bridge and one double bond.")
def f(c):
    page(c, FULL, 1.25)
    for k, (record, name) in enumerate((("caprolactam", "caprolactam"), ("delta-valerolactone", "δ-valerolactone"), ("norbornene", "norbornene"))):
        x = (k + 0.5) * W / 3
        shape(c, record, x, 1.9, bond=0.7)
        words(c, x, 0.3, name, GREY)

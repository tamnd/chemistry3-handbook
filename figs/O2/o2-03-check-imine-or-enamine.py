"""O2, Chapter 3, fig:imi-check-amines. Four amines, for the check."""

from _o2_03 import FULL, card, figure, page, sk, tag

H = 1.35


@figure("o2-03-check-imine-or-enamine", size=(FULL, H), aspect="auto", kind="structure",
        alt="Four skeletal formulas with the letters A to D. A: a chain of three carbon atoms with NH2. B: a ring of six atoms with an oxygen atom and "
            "an NH. C: a nitrogen atom with three groups of two carbon atoms. D: a benzene ring with NH2.")
def amines(c):
    page(c, FULL, H)
    for k, (t, name) in enumerate((("A", "propan-1-amine"), ("B", "morpholine"), ("C", "triethylamine"), ("D", "aniline"))):
        x = 0.1 + 3.36 * k
        card(c, x, 0.1, x + 3.18, 3.3)
        tag(c, x + 0.4, 2.9, t)
        sk(c, name, x + 1.65, 1.5, 0.62)

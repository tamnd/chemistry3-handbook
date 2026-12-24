"""O2, Chapter 3, fig:imi-check-partners. Three imines, for the check."""

from _o2_03 import FULL, card, figure, page, sk, tag

H = 1.45


@figure("o2-03-check-name-partners", size=(FULL, H), aspect="auto", kind="structure",
        alt="Three skeletal formulas with the letters A, B and C. A: a carbon atom with two CH3 groups and a double bond to nitrogen, which carries a "
            "benzene ring. B: a benzene ring with CH=N and a chain of three carbon atoms on nitrogen. C: a CH3 group with CH=N and a benzene ring on "
            "nitrogen.")
def partners(c):
    page(c, FULL, H)
    for x0, x1, t, name in ((0.1, 4.2, "A", "imine-acetone-aniline"), (4.45, 9.3, "B", "imine-benzaldehyde-propylamine"), (9.55, 13.36, "C", "imine-ethanal-aniline")):
        card(c, x0, 0.1, x1, 3.55)
        tag(c, x0 + 0.4, 3.15, t)
        sk(c, name, (x0 + x1) / 2 + 0.1, 1.65, 0.62)

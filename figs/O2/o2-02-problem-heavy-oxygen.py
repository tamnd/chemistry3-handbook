"""O2, Chapter 2, fig:add-problem-oxygen. Two reactions, each with one marked oxygen atom. The products carry no mark."""

from _o2_02 import FULL, ce, figure, full, page, sign, sk, tag

H = 2.6


@figure("o2-02-problem-heavy-oxygen", size=(FULL, H), aspect="auto", kind="structure",
        alt="Line 1: cyclohexanecarbaldehyde with a full oxygen atom and two CH3OH give an acetal with two OCH3 groups, and water. Line 2: this acetal and water with a full oxygen atom give the aldehyde "
            "and two CH3OH. The products have no marks.")
def heavy(c):
    page(c, FULL, H)
    b = 0.62
    for k, y in enumerate((4.95, 1.6)):
        tag(c, 0.35, y + 1.1, str(k + 1))
        left, right = ("cyclohexanecarbaldehyde", "cyclohexanecarbaldehyde-dimethyl-acetal")[:: 1 - 2 * k]
        d = sk(c, left, 2.5, y, bond=b)
        c.text((4.45, y), "$+$")
        if k == 0:
            full(c, d.atom(1))
            c.text((5.45, y), r"$2\,$" + ce("CH3OH"))
        else:
            c.text((5.3, y), ce("H2"), pos="left", gap=0)
            full(c, (5.52, y))
        sign(c, 7.05, y, "->", 0.9)
        sk(c, right, 9.4, y, bond=b)
        c.text((11.35, y), "$+$")
        c.text((12.3, y), ce("H2O") if k == 0 else r"$2\,$" + ce("CH3OH"))
    c.segment((0.1, 3.25), (13.35, 3.25), color="light", width=0.8)

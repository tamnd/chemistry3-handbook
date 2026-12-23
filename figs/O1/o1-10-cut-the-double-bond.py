"""O1, Chapter 10, fig:alk-cut. 2-Methylbut-2-ene is cut, and O goes on both ends."""

from _o1_10 import GREY, HIGH, mid, mol, page, skel, way, words

from chb.figlib import FULL, figure

H = 1.8


@figure("o1-10-cut-the-double-bond", size=(FULL, H), kind="structure",
        alt="2-Methylbut-2-ene with a dashed line that cuts through its double bond, an arrow with the word ozone, and the two pieces: propan-2-one and ethanal, each with a double bond to "
            "oxygen where the cut was.")
def cut(c):
    page(c, FULL, H)
    a, b, d = (mol(k).counts for k in ("2-methylbut-2-ene", "acetone", "ethanal"))
    assert all(a[s] == b[s] + d[s] for s in ("C", "H")) and b["O"] == d["O"] == 1
    k = skel(c, "2-methylbut-2-ene", 1.0, 2.6, bond=0.95)
    m = mol("2-methylbut-2-ene")
    i, j = next((x.a + 1, x.b + 1) for x in m.bonds if x.order == 2)
    p, q = k.atom(i), k.atom(j)
    u = q - p
    n = [-u[1], u[0]]
    n = [n[0] / 0.95, n[1] / 0.95]
    h = (p + q) / 2
    c.segment((h[0] - 1.05 * n[0], h[1] - 1.05 * n[1]), (h[0] + 1.05 * n[0], h[1] + 1.05 * n[1]), color=HIGH, width=1.4, dash="dashed")
    words(c, 2.1, 0.7, "2-methylbut-2-ene", GREY)
    way(c, 4.6, 2.6, 1.7)
    words(c, 5.45, 2.95, "ozone,")
    words(c, 5.45, 2.25, "second step", GREY)
    mid(c, "acetone", 8.3, 2.6, bond=0.95)
    words(c, 8.3, 0.7, "propan-2-one", GREY)
    words(c, 10.0, 2.6, "+")
    mid(c, "ethanal", 11.8, 2.6, bond=0.95)
    words(c, 11.8, 0.7, "ethanal", GREY)

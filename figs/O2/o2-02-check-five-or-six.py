"""O2, Chapter 2, fig:add-check-ring. An open chain of five carbon atoms with C=O at its end and the letters a to d at the OH groups."""

from _o2_02 import CENTRE, FULL, figure, page, ring, sk, tag

H = 1.7


@figure("o2-02-check-five-or-six", size=(FULL, H), aspect="auto", kind="structure",
        alt="A chain of five carbon atoms. The last one on the right is the carbon atom of C=O. Going to the left from it, the OH groups have the letters a, b, c and d. Group d "
            "is at the left end of the chain.")
def five_or_six(c):
    page(c, FULL, H)
    d = sk(c, "ribose-open", 6.7, 2.15, bond=1.15)
    ring(c, d.atom(5), CENTRE, 0.2, 1.4)
    for n, t, dx, dy in ((9, "c", 0.75, 0), (7, "a", 0.75, 0), (8, "b", 0.75, 0), (10, "d", -0.75, 0)):
        p = d.atom(n)
        tag(c, p[0] + dx, p[1] + dy, t)

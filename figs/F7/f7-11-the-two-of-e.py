"""F7, Chapter 11, fig:oct-two-of-e. The two combinations of the row eg and the two d orbitals."""

from _f7_11 import NAME, balls, d_cloud, edges, page, paint, pattern, signs, sticks

from chb.figlib import FULL, figure


@figure("f7-11-the-two-of-e", size=(FULL, 2.3), kind="orbital",
        alt="Four octahedra in two pairs. In the first pair the two ligands on the upright axis have large plus clouds and the four others have small minus clouds. Beside it is the orbital z squared with two long lobes and a ring. In the second pair two ligands on x have plus, two on y have minus, and two on z have nothing. Beside it is the clover leaf x squared minus y squared.")
def pair(c):
    page(c, FULL, 2.3)
    for k, n in enumerate(("z2", "x2")):
        v = (28, 20, 1.2, (1.75 + 6.8 * k, 3.3))
        p = pattern(n)
        paint(edges(c, v) + sticks(c, v) + signs(c, v, p, 0.36, top=2, size="small"))
        c.label((v[3][0], 0.95), "(" + ", ".join(str(q) for q in p) + ")", pos="center", size="small")
        v = (28, 20, 1.2, (4.95 + 6.8 * k, 3.3))
        paint(edges(c, v) + sticks(c, v, metal=False) + balls(c, v, r=0.1) + d_cloud(c, v, n, 0.86))
        c.label((v[3][0], 0.95), NAME[n], pos="center", size="small")
    c.segment((6.73, 0.4), (6.73, 5.5), color="#CBD5E1", width=0.8)
    c.text((6.73, 0.12), "in the order z, −z, x, −x, y, −y", size="footnotesize", color="mutedtext")

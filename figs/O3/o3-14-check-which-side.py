"""O3, Chapter 14: check which side."""

from _o3_14 import places
from _o3_14_draw import FULL, page, cage, IN, math, words, figure


@figure("o3-14-check-which-side", size=(FULL, 2.35), aspect="auto", kind="structure",
        alt="Four cages with numbers from 1 to 4, each with a guest Y, drawn from different sides. The handle of the third "
            "one points down, and the handle of the fourth one points to the left.")
def check_which_side(c):
    page(c, FULL, 2.35)
    P = places("norbornane")
    M = [(e, -x, y, z) for e, x, y, z in P]
    def rolled(places, a):
        s, k = math.sin(math.radians(a)), math.cos(math.radians(a))
        return [(e, k * x - s * y, s * x + k * y, z) for e, x, y, z in places]
    for k, (p, i, h, t, v) in enumerate(((P, 1, 9, 24, 24), (M, 1, 8, -22, 28), (rolled(P, 180), 4, 15, 22, 24), (rolled(P, 90), 5, 17, -35, 22))):
        x = 1.75 + 3.35 * k
        cage(c, p, (x, 3.3), 0.72, t, v, guests=[(i, h, "Y", IN)], names=" " * 7)
        words(c, x, 0.4, str(k + 1))

"""O3, Chapter 14: wing in the way."""

from _o3_14 import places
from _o3_14_draw import FULL, page, A, cage, ENDO, GREY, np, OUT, tint, turned, words, figure


@figure("o3-14-wing-in-the-way", size=(FULL, 2.65), aspect="auto", kind="molecule-3d",
        alt="At the left the cage from the side, with the leaving group as a large ball under the cage at C2, and the "
            "hydrogen atom of C6 beside it. At the right the same cage with two methyl groups at C6, one of which presses "
            "against the ball.")
def wing_in_the_way(c):
    page(c, FULL, 2.65)
    P = places("norbornane")
    def ball(at, x, y, r, ink, k=0.75):
        c.circle((x, y), r, fill=tint(ink, k), color=ink, width=1.1, layer=2)
    for k, (x, big) in enumerate(((3.0, False), (9.9, True))):
        y, z = 4.65, 0.84
        def spot(i, h, reach):
            a, b = np.array(P[i][1:]), np.array(P[h][1:])
            return np.array([x, y]) + z * turned(a + (b - a) / np.linalg.norm(b - a) * reach, 0, 10)[:2]
        q = spot(1, ENDO, 2.0)
        m = spot(5, 18, 1.53 if big else 1.09)
        ball(c, *q, 1.45 * z, OUT)
        ball(c, *m, (1.9 if big else 1.1) * z, A if big else GREY)
        if big:
            ball(c, *spot(5, 17, 1.53), 1.9 * z, A, 0.9)
        for p, r, ink in ((q, 1.45, OUT), (m, 1.9 if big else 1.1, A if big else GREY)):
            c.circle(tuple(p), r * z, color=ink, width=1.1, layer=2)
        cage(c, P, (x, y), z, 0, 10, names="12 4 67", guests=[(1, ENDO, "X", OUT), (5, 18, "Me" if big else "H", A if big else GREY)] + ([(5, 17, "Me", A)] if big else []), nudge={1: (0, 0.3), 4: (0.25, 0.1), 6: (-0.27, 0.12)})
        words(c, x, 0.35, "two methyl groups on C6" if big else "a hydrogen atom on C6")

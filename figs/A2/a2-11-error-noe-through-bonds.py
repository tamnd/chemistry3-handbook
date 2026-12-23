"""A2, Chapter 11, fig:noe-through-bonds. 1-Ethyl-8-methylnaphthalene: along the bonds, and through space."""

from itertools import pairwise

from _a2_11 import FULL, NOE, WRONG, between, cross, figure, frames, hook, math, molecules, np, page, plain, words

NAME = "1-ethyl-8-methylnaphthalene"


@figure("a2-11-error-noe-through-bonds", size=(FULL, 2.8), aspect="auto", kind="structure",
        alt="The same molecule two times: two rings that share one side, with a CH2 of an ethyl group and a CH3 group side by side on top. Left, with "
            "a cross: the way along the bonds from a hydrogen atom of the one group to one of the other, with the numbers 1 to 6. Right, "
            "with a hook: a short dotted thread between the two hydrogen atoms, 2.1 angstroms.")
def both(c):
    page(c, FULL, 2.8)
    xy = np.asarray(molecules.structure(f"structures/{NAME}.yaml").xy, float)
    v = xy[2] - xy[1] + xy[10] - xy[11]                                    # from the two groups to their ring atoms: this points down
    turn = -90 - math.degrees(math.atan2(v[1], v[0]))
    for k, (x, a, _) in enumerate(frames(c, ("along the bonds", "through space"), 6.4)):
        d = plain(c, NAME, x, 2.75, 1.05, turn=turn)
        at = np.asarray(d.at, float)
        p, q = at[1], at[11]
        s = 1 if q[0] > p[0] else -1
        h, g = p + 0.95 * np.array([0.5 * s, 0.86]), q + 0.95 * np.array([-0.5 * s, 0.86])
        h, g = p + (h - p) * 0.75, q + (g - q) * 0.75
        for u, w in ((p, h), (q, g)):
            c.segment(u, u + 0.72 * (w - u), color="ink", width=1.0)
            words(c, *w, "H", size="footnotesize")
        if k == 0:
            cross(c, a + 0.4, 5.95, 0.17)
            way = [h, p, at[2], at[12], at[10], q, g]
            mid = at[12]
            for n, (u, w) in enumerate(pairwise(way), 1):
                e = (w - u) / np.linalg.norm(w - u)
                u2, w2 = u + (0.2 * e if n == 1 else 0), w - (0.2 * e if n == 6 else 0)
                c.segment(u2, w2, color=WRONG, width=2.6)
                t = np.array([-e[1], e[0]])
                away = -1 if n in (1, 6) else 1
                t = t * (1 if np.dot(t, np.array([mid[0], 9.0]) - (u + w) / 2) > 0 else -1)
                words(c, *((u + w) / 2 + 0.27 * t * away), str(n), colour=WRONG, size="footnotesize")
        else:
            hook(c, a + 0.4, 5.95, 0.2)
            m = between(c, h, g, colour=NOE, bend=0.35 * s, short=0.2, width=2.0)
            words(c, m[0], m[1] + 0.32, "2.1 Å", colour=NOE)

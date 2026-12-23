"""A2, Chapter 11, fig:noe-check-pairs. p-Cymene with four pairs of hydrogen atoms."""

from _a2_11 import FULL, NOE, between, figure, hydrogens, math, molecules, np, page, plain, words


@figure("a2-11-check-noe", size=(FULL, 3.0), aspect="auto", kind="structure",
        alt="A ring with a CH3 group at the left end and a propan-2-yl group at the right end. The four hydrogen atoms of the ring and the one of the CH are drawn. "
            "Dotted threads mark four pairs: P joins two ring hydrogen atoms that are next door, Q the CH3 group and the ring hydrogen "
            "atom beside it, R the CH of the propan-2-yl group and the ring hydrogen atom beside it, and S the CH3 group and the CH.")
def pairs(c):
    page(c, FULL, 3.0)
    name = "1-methyl-4-propan-2-ylbenzene"
    xy = np.asarray(molecules.structure(f"structures/{name}.yaml").xy, float)
    turn = -math.degrees(math.atan2(*(xy[5] - xy[0])[::-1]))
    d = plain(c, name, 6.6, 2.85, 1.12, turn=turn, h=(3, 4, 6, 9, 10), letters=[1], move={6: -65, 7: 5, "H5": 85})
    ring_h = {i: np.array(d.at[hydrogens(d, i)[0]], float) for i in (2, 3, 5, 8, 9)}
    methyl = np.array(d.at[0], float)
    _, right = sorted((i for i in (2, 3, 8, 9) if ring_h[i][1] > methyl[1]), key=lambda i: ring_h[i][0])
    a, b = sorted((i for i in (2, 3, 8, 9) if ring_h[i][1] < methyl[1]), key=lambda i: ring_h[i][0])
    for p, q, t, bend, away in ((ring_h[a], ring_h[b], "P", -0.35, (0, -0.32)), (methyl, ring_h[a], "Q", -0.25, (-0.25, -0.22)),
                                (ring_h[right], ring_h[5], "R", -0.3, (-0.02, -0.36))):
        m = between(c, p, q, colour=NOE, bend=bend, short=0.32, width=1.9)
        words(c, m[0] + away[0], m[1] + away[1], t, colour=NOE)
    p, q, t = methyl, ring_h[5], np.linspace(0, 1, 90)[:, None]
    up = (1 - t) ** 3 * p + 3 * t * (1 - t) ** 2 * (p + (0, 4.5)) + 3 * t ** 2 * (1 - t) * (q + (0.35, 3.6)) + t ** 3 * q
    up = up[(np.hypot(*(up - p).T) > 0.32) & (np.hypot(*(up - q).T) > 0.32)]
    c.path(up, color=NOE, width=1.9, dash="dotted", arrow="<->")
    m = max(up, key=lambda z: z[1])
    words(c, m[0], m[1] + 0.33, "S", colour=NOE)

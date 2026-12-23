"""A2, Chapter 12, fig:hnd-distances. Six distances from the centre of carvone, in both hands. The moving twin is interactive/mirror-keeps-distances."""

from _a2_12 import CENTRE, FULL, carvones, figure, it, models, mole, np, page, tint, words

COLOURS = "real"
SIX = ((1, "CH$_3$"), (7, "CO"), (8, "O"), (10, "CH$_3$"), (11, "CH$_2$"), (3, "CH"))      # numbers of the record
KEYS = "abcdef"


@figure("a2-12-mirror-keeps-distances", size=(FULL, 3.35), aspect="auto", kind="molecule-3d",
        alt="Models of the two carvones on both sides of a mirror. Six atoms have the letters a to f. A table below gives the distance of each of them from the centre, "
            "and the numbers for the two hands are the same.")
def distances(c):
    page(c, FULL, 3.35)
    m = 2.54 * FULL / 2
    r, s, xyz, back = carvones()
    own, other = (np.array(mole.solid(k)[1]) for k in (r, s))
    c.path([(m - 0.05, 3.05), (m + 0.05, 3.05), (m + 0.05, 8.3), (m - 0.05, 8.3)], closed=True, fill=tint("#1D4ED8", 0.7), color="muted", width=0.6)
    for mol, places, x, name, side in ((r, xyz, m - 3.4, "R", -1), (s, back, m + 3.4, "S", 1)):
        at = (x, 5.8)
        models.molecule(c, mol, scale=0.55, at=at, xyz=places, hydrogens=False)
        spot = lambda i: models._place(places[i], 0, 0, at, 0.55)[0]
        o = spot(4)
        c.circle(tuple(o), 0.33, color=CENTRE, width=2.0)
        for (n, _), k in zip(SIX, KEYS, strict=True):
            p = spot(n - 1)
            u = (p - o) / np.linalg.norm(p - o) if k != "b" else np.array([side * 0.75, -0.66])      # b goes into the ring
            c.circle(tuple(p + 0.46 * u), 0.2, color="ink", fill="white", width=0.7)
            words(c, *(p + 0.46 * u), k)
        words(c, x, 3.3, it(name))
    xs = [3.6 + 1.6 * k for k in range(6)]
    for x, k in zip(xs, KEYS, strict=True):
        words(c, x, 2.4, k)
    c.segment((0.3, 2.1), (13.1, 2.1), color="ink", width=0.8)
    for y, name, at in ((1.65, "R", own), (1.05, "S", other)):
        words(c, 0.5, y, it(name) + ", in Å", pos="right")
        for x, (n, _) in zip(xs, SIX, strict=True):
            d, e = (np.linalg.norm(q[n - 1] - q[4]) for q in (own, other))
            assert abs(d - e) < 0.004
            words(c, x, y, f"{np.linalg.norm(at[n - 1] - at[4]):.2f}")
    words(c, m, 0.35, "from the centre (ring) to the atoms a to f", "mutedtext")

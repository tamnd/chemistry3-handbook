"""O3, Chapter 2: neighbours too close."""

from _o3_02_draw import FULL, page, bond_letters, LARGE_RING, math, np, SMALL_RING, words, figure


@figure("o3-02-neighbours-too-close", size=(FULL, 2.5), aspect="auto", kind="structure",
        alt="2,2,3,3-Tetramethylbutane in two views. Along the middle bond three CH3 groups in front stand between three "
            "behind, 60 degrees apart, and six dashed lines join the neighbours round the ring. From the side the middle bond "
            "carries three CH3 groups at each end.")
def neighbours_too_close(c):
    page(c, FULL, 2.5)
    x, y, r = 3.0, 3.3, 1.75
    spots = []
    for k in range(6):
        a = math.radians(90 + 60 * k)
        front = k % 2 == 0
        ink = LARGE_RING if front else SMALL_RING
        e = np.array([math.cos(a), math.sin(a)])
        p = np.array([x, y]) + r * e
        spots.append(p)
        c.segment(np.array([x, y]) + (0 if front else 0.62) * e, p - 0.42 * e, color=ink, width=1.8, layer=2 if front else 1)
    c.circle((x, y), 0.62, color=SMALL_RING, width=1.8)
    c.circle((x, y), 0.07, fill=LARGE_RING, color=LARGE_RING, width=0.6)
    for k, p in enumerate(spots):
        q = spots[(k + 1) % 6]
        u = (q - p) / np.linalg.norm(q - p)
        c.segment(p + 0.52 * u, q - 0.52 * u, color="#BE123C", width=1.2, dash="dashed")
        words(c, *p, "$\\mathrm{CH_3}$", LARGE_RING if k % 2 == 0 else SMALL_RING)
    words(c, x, 0.45, "along the middle bond: six close pairs")
    p, q = np.array([8.7, 3.3]), np.array([11.1, 3.3])
    c.segment(p, q, color="ink", width=1.6)
    for o, s, ink in ((p, -1, LARGE_RING), (q, 1, SMALL_RING)):
        for dx, dy in ((0.95, 1.05), (1.25, -0.15), (0.75, -1.25)) if s < 0 else ((0.95, -1.05), (1.25, 0.15), (0.75, 1.25)):
            e = np.array([s * dx, dy])
            n = np.linalg.norm(e)
            c.segment(o, o + e * (1 - 0.42 / n), color=ink, width=1.8)
            words(c, *(o + e * (1 + 0.08 / n)), "$\\mathrm{CH_3}$", ink)
        bond_letters(c, o, "C", 0.2, ink)
    words(c, 9.9, 0.45, "from the side")

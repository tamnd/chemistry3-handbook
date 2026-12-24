"""O2, Chapter 14, fig:ser-flat-plate. Two flat links with one carbon atom between them, the still picture of interactive/flat-plate-turn."""

from _o2_14 import CENTRE, IN, NOTE, OUT, balls, math, models, np, page, plates, tint, words

from chb.figlib import FULL, figure

H = 2.6
LEFT, RIGHT = -120, 130                       # the turns of the two bonds, in degrees
FIRST, SECOND = ("CA0", "O0", "CA", "H"), ("CA", "O", "CA2", "H2")


@figure("o2-14-flat-plate-turn", size=(FULL, H), aspect="auto", kind="molecule-3d",
        alt="Two pale flat plates that meet at one brown carbon atom with a side chain. In each plate lie a C=O group, an N-H group and the bond between them. Curved arrows go round the "
            "bond on the left and the bond on the right of the brown atom. In this setting the chain is stretched, and the two C=O groups point to opposite sides.")
def two_plates(c):
    page(c, FULL, H)
    p = plates(LEFT, RIGHT)
    turn, tilt, s, x, y = -8, 20, 1.36, 6.8, 3.45
    mid = np.mean([p["N"], p["CA"], p["C"]], axis=0)

    def spot(q):
        v = models.view(np.asarray(q) - mid, turn, tilt)
        return np.array([x, y]) + s * v[..., :2]

    for names, ink in ((FIRST, CENTRE), (SECOND, IN)):
        q = np.array([p[k] for k in names])
        m = q.mean(axis=0)
        q = np.array([v if k == "CA" else m + 1.3 * (v - m) for k, v in zip(names, q, strict=True)])         # the corner at the brown atom stays there
        c.polygon(spot(q), fill=tint(ink, 0.84), color=ink, width=0.9)
    bonds = [("CA0", "C0"), ("C0", "O0"), ("C0", "N"), ("N", "H"), ("N", "CA"), ("CA", "CB"), ("CA", "C"), ("C", "O"), ("C", "N2"), ("N2", "H2"), ("N2", "CA2")]
    places = {k: (k[0], v) for k, v in p.items()}
    at, _ = balls(c, places, bonds, x, y, s, turn, tilt, near=("N", "CA", "C"), colours={"CA": OUT, "CB": NOTE}, size=0.23, letters=("O0", "O", "N", "N2"), double=(("C0", "O0"), ("C", "O")))
    for k, dx in (("O0", 0), ("O", 0), ("N", 0), ("N2", 0), ("H", 0.32), ("H2", -0.32)):
        words(c, at[k][0] + dx, at[k][1], k[0])
    words(c, *(at["CB"] + (-0.05, 0.45)), "side chain", NOTE)
    for a, b, name in (("N", "CA", "turn 1"), ("CA", "C", "turn 2")):
        m, u = (at[a] + at[b]) / 2, (at[b] - at[a]) / np.linalg.norm(at[b] - at[a])
        v = np.array([-u[1], u[0]])
        t = np.linspace(math.radians(-150), math.radians(150), 40)
        c.path(m + 0.13 * np.cos(t)[:, None] * u + 0.42 * np.sin(t)[:, None] * v, color=OUT, width=1.2, arrow="->")
        words(c, *(at["CA"] + (-0.69 if a == "N" else 0.32, -1.9)), name, OUT)
    words(c, 1.0, 6.15, "plate 1", CENTRE, "right")
    words(c, 12.45, 6.15, "plate 2", IN, "left")

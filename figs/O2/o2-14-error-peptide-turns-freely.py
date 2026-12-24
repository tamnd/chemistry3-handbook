"""O2, Chapter 14, fig:ser-error-turn. A turn at the C-N bond breaks the flat plate, and a turn at the carbon atom with the side chain does not."""

from _o2_14 import CENTRE, IN, NOTE, OUT, balls, cross, hook, math, models, np, page, plates, tint, words

from chb.figlib import FULL, figure

H = 2.45
TURN = 60                                   # degrees round the C-N bond, in the wrong picture


def around(p, a, b, angle):
    """The point p turned by an angle in degrees round the axis from a to b."""
    u, v, t = (b - a) / np.linalg.norm(b - a), p - a, math.radians(angle)
    return a + v * math.cos(t) + np.cross(u, v) * math.sin(t) + u * (u @ v) * (1 - math.cos(t))


def curl(c, p, q, name, dx, dy):
    """An arrow round the bond from p to q, and its name."""
    m, u = (p + q) / 2, (q - p) / np.linalg.norm(q - p)
    v = np.array([-u[1], u[0]])
    t = np.linspace(math.radians(-150), math.radians(150), 40)
    c.path(m + 0.13 * np.cos(t)[:, None] * u + 0.42 * np.sin(t)[:, None] * v, color=OUT, width=1.2, arrow="->")
    words(c, m[0] + dx, m[1] + dy, name, OUT)


@figure("o2-14-error-peptide-turns-freely", size=(FULL, H), aspect="auto", kind="molecule-3d",
        alt="Left, with a red cross: one flat link is turned at the bond between C=O and nitrogen, and its pale plate is broken along this bond into two halves. Right, with a green hook: two "
            "whole plates meet at a brown carbon atom with a side chain, and the arrow of the turn goes round a bond of this carbon atom.")
def two_turns(c):
    page(c, FULL, H)
    p = plates(-120, 130)
    near = ("CA0", "C0", "O0", "N", "H", "CA")
    # left: the half with the nitrogen atom is turned
    left = {k: p[k] for k in near}
    left["H"], left["CA"] = around(p["H"], p["C0"], p["N"], TURN), around(p["CA"], p["C0"], p["N"], TURN)
    right = {k: v for k, v in p.items()}
    for q, x, y, s, turn, tilt, ends in ((left, 2.75, 3.4, 1.1, -8, 20, near), (right, 9.2, 3.3, 0.9, -8, 20, ("N", "CA", "C"))):
        mid = np.mean([q[k] for k in ends], axis=0)

        def spot(v, mid=mid, x=x, y=y, s=s, turn=turn, tilt=tilt):
            return np.array([x, y]) + s * models.view(np.asarray(v) - mid, turn, tilt)[..., :2]

        if q is left:
            m = (p["CA0"] + p["O0"] + p["CA"] + p["H"]) / 4
            f = {k: m + 1.25 * (p[k] - m) for k in ("CA0", "O0", "CA", "H")}                                    # the corners of the whole plate
            low, high = (f["CA0"] + f["H"]) / 2, (f["O0"] + f["CA"]) / 2                                       # the plate breaks from low to high
            c.polygon(spot(np.array([f["CA0"], f["O0"], high, low])), fill=tint(CENTRE, 0.82), color=CENTRE, width=0.9)
            c.polygon(spot(np.array([around(v, p["C0"], p["N"], TURN) for v in (low, high, f["CA"], f["H"])])), fill=tint(OUT, 0.82), color=OUT, width=0.9)
        else:
            for names, ink in ((("CA0", "O0", "CA", "H"), CENTRE), (("CA", "O", "CA2", "H2"), IN)):
                f = np.array([q[k] for k in names])
                m = f.mean(axis=0)
                c.polygon(spot(np.array([v if k == "CA" else m + 1.25 * (v - m) for k, v in zip(names, f, strict=True)])), fill=tint(ink, 0.84), color=ink, width=0.9)
        bonds = [("CA0", "C0"), ("C0", "O0"), ("C0", "N"), ("N", "H"), ("N", "CA"), ("CA", "CB"), ("CA", "C"), ("C", "O"), ("C", "N2"), ("N2", "H2"), ("N2", "CA2")]
        bonds = [e for e in bonds if e[0] in q and e[1] in q]
        at, _ = balls(c, {k: (k[0], v) for k, v in q.items()}, bonds, x, y, s, turn, tilt, near=ends, colours={"CA": OUT, "CB": NOTE}, size=0.21,
                      letters=[k for k in ("O0", "O", "N", "N2") if k in q], double=(("C0", "O0"), ("C", "O")))
        for k in ("O0", "O", "N", "N2"):
            if k in q:
                words(c, *at[k], k[0])
        if q is left:
            curl(c, at["C0"], at["N"], "turn", -0.25, -1.25)
        else:
            words(c, *(at["CB"] + (0, 0.42)), "side chain", NOTE)
            curl(c, at["CA"], at["C"], "turn", -0.4, -0.8)
    cross(c, 0.5, 5.8, 0.2)
    hook(c, 6.3, 5.8, 0.22)
    words(c, 2.75, 0.45, "at the C-N bond: the plate breaks")
    words(c, 9.6, 0.45, "at the carbon atom: both plates stay flat")

"""P4, Chapter 9, fig:alo-springs-in-a-molecule. The still picture of interactive/springs-in-a-molecule: N2O5 with its bonds as springs."""

from _p4_09 import ATOMS, BONDS, COOL, FULL, GREY, HOT, INK, SMALL, math, np, page, pl, text, tint

from chb.figlib import figure

H = 2.7
TURN, TILT, SCALE, AT = 25, 12, 1.85, (5.1, 3.45)


def place(p):
    """The page place and the depth of a point, seen as on the web page (turn, then tilt, both in degrees)."""
    a, b = math.radians(TURN), math.radians(TILT)
    x, z = p[0] * math.cos(a) + p[2] * math.sin(a), p[2] * math.cos(a) - p[0] * math.sin(a)
    y, z = p[1] * math.cos(b) - z * math.sin(b), p[1] * math.sin(b) + z * math.cos(b)
    f = 14 / (14 - z)
    return np.array([AT[0] + SCALE * f * x, AT[1] + SCALE * f * y]), z


@figure("p4-09-springs-in-a-molecule", size=(FULL, H), kind="molecule-3d",
        alt="A molecule of seven atoms with springs in the place of its bonds. An oxygen atom is the bridge in the middle, with a nitrogen atom on each side, and each nitrogen has two more oxygen atoms. The spring from the bridge "
            "to the right nitrogen is red and thick.")
def springs(c):
    page(c, FULL, H)
    at = [place(p[1:]) for p in ATOMS]
    for i, j in BONDS:
        p, q = at[i][0], at[j][0]
        u = (q - p) / np.hypot(*(q - p))
        a, b = p + 0.36 * u, q - 0.36 * u
        if (i, j) == (0, 4):
            c.segment(a, b, color=tint(HOT, 0.6), width=7)
        pl.spring(c, a, b, 6, 0.3, 0.08, color=HOT if (i, j) == (0, 4) else GREY)
    for (name, *_), (p, _) in sorted(zip(ATOMS, at, strict=True), key=lambda v: v[1][1]):
        k = COOL if name == "N" else INK
        c.circle(p, 0.36, n=60, color=k, fill=tint(k, 0.8), width=1.1)
        text(c, *p, name, "ink")
    mid = (at[0][0] + at[4][0]) / 2
    text(c, mid[0] + 0.55, mid[1] + 1.55, "It opens here.", HOT, "right", gap=0)
    c.arrow((mid[0] + 0.65, mid[1] + 1.3), mid + np.array([0.2, 0.38]), color=HOT, width=0.8)
    text(c, 9.8, 2.6, "oxygen: O", INK, "right", gap=0, size=SMALL)
    text(c, 9.8, 2.15, "nitrogen: N", COOL, "right", gap=0, size=SMALL)
    text(c, 9.8, 1.45, "drawn from", INK, "right", gap=0, size=SMALL)
    text(c, 9.8, 1.05, "round lengths", INK, "right", gap=0, size=SMALL)

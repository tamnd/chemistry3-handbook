"""I2, Chapter 2, fig:lig-check-mu. Three drawings with two metals each, for the question where a ligand stands between."""

import math

from _i2_02 import HUE, atom, bond, chelate, letter, metal, page, panel

from chb.figlib import FULL, figure

SCALE = 0.0088


def ring(c, o, way):
    """An oxalate on a metal at o that opens to the right (way 1) or to the left (way -1)."""
    pts = [(o[0] + way * SCALE * x, o[1] + SCALE * y) for x, y in chelate(201.0, 80.5, (128, 155, 128))]
    for i, (p, q) in enumerate(zip(pts, pts[1:], strict=False)):
        bond(c, p, q, 0.23 if i == 0 else 0, 0.23 if i == 2 else 0)
    for i, s in ((1, 1), (2, -1)):
        a = math.radians(52)
        q = (pts[i][0] + way * SCALE * 122 * math.cos(a), pts[i][1] + s * SCALE * 122 * math.sin(a))
        bond(c, pts[i], q, 0, 0.16, order=2, gap=0.05)
        letter(c, q, "O", "O")
    for p in (pts[0], pts[-1]):
        bond(c, o, p, 0.31, 0.23)
        atom(c, p, "O", r=0.23)
    metal(c, o, "M", 0.31)


@figure("i2-02-check-find-the-mu", size=(FULL, 2.65), aspect="auto", kind="structure",
        alt="Drawing 1: two metals M joined through the oxygen of one hydroxide. Drawing 2: two metals M apart from each other, each with an oxalate of "
            "its own that holds with two oxygen atoms. Drawing 3: two metals M with a pyrazine ring between them, one nitrogen on each metal.")
def check_find_the_mu(c):
    page(c, FULL, 2.65)
    panel(c, 0.1, 3.1, 4.6, 6.6)
    panel(c, 4.75, 3.1, 13.35, 6.6)
    panel(c, 0.1, 0.15, 13.35, 2.95)
    for n, p in ((1, (0.45, 6.2)), (2, (5.1, 6.2)), (3, (0.45, 2.55))):
        c.text(p, rf"\strut\textbf{{{n}}}", gap=0)
    o, r = (2.35, 4.95), SCALE * 194
    ends = [(o[0] + s * r * math.sin(math.radians(62)), o[1] - r * math.cos(math.radians(62))) for s in (-1, 1)]
    for p in ends:
        bond(c, o, p, 0.27, 0.31)
        metal(c, p, "M", 0.31)
    h = (o[0], o[1] + 0.82)
    bond(c, o, h, 0.27, 0.16)
    letter(c, h, "H", "H")
    atom(c, o, "O", r=0.27)
    o, r = (6.73, 1.55), 0.0083 * 139
    six = [(o[0] + r * math.cos(math.radians(60 * k)), o[1] + r * math.sin(math.radians(60 * k))) for k in range(6)]
    for k in range(6):
        bond(c, six[k], six[(k + 1) % 6], 0.24 if k in (0, 3) else 0, 0.24 if k in (2, 5) else 0)
    for k in (1, 3, 5):
        i, j = (tuple(z + 0.17 * (w - z) for z, w in zip(s, o, strict=True)) for s in (six[k], six[(k + 1) % 6]))
        bond(c, i, j, 0.26 if k == 3 else 0.05, 0.26 if k == 5 else 0.05)
    for k, s in ((0, 1), (3, -1)):
        m = (six[k][0] + s * SCALE * 210, o[1])
        bond(c, six[k], m, 0.24, 0.31, colour=HUE["N"])
        atom(c, six[k], "N", r=0.24)
        metal(c, m, "M", 0.31)
    ring(c, (5.6, 4.85), 1)
    ring(c, (12.5, 4.85), -1)

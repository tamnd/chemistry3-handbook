"""F4, Chapter 4, fig:cpx-two-teeth. Ethane-1,2-diamine on its own, on one cobalt, and three of it on one cobalt."""

import math

from _f4_complex import ACROSS, ball, brackets, centre, hashed, page, places, plain, wedge
from _f4_tags import MARK, STRUT

from chb.figlib import FULL, figure

COLOURS = "real"
N_BLUE = "#1D4ED8"


@figure("f4-04-two-teeth", size=(FULL, 2.2), aspect="auto", kind="structure",
        alt="Three drawings. One: a molecule H2N, CH2, CH2, NH2 with a pair of dots on each nitrogen. Two: both nitrogens of it hold "
            "one cobalt, so cobalt, two nitrogens and two carbons make a ring of five. Three: cobalt with six nitrogens at the places "
            "of an octahedron, and three arcs that join them in pairs of neighbours, in brackets with the charge 3 plus.")
def two_teeth(c):
    page(c, FULL, 2.2)
    x, y = 2.05, 3.1
    at = {"N1": (x - 1.15, y - 0.55), "C1": (x - 0.6, y + 0.45), "C2": (x + 0.6, y + 0.45), "N2": (x + 1.15, y - 0.55)}
    for a, b in (("N1", "C1"), ("C1", "C2"), ("C2", "N2")):
        plain(c, at[a], at[b], 0.27, 0.27)
    for k, w in (("N1", r"\mathrm{H_2N}"), ("C1", r"\mathrm{H_2C}"), ("C2", r"\mathrm{CH_2}"), ("N2", r"\mathrm{NH_2}")):
        side = -0.2 if k[1] == "1" else 0.2
        c.label((at[k][0] + side, at[k][1]), w, pos="center", color=N_BLUE if k[0] == "N" else "ink")
    for k, s in (("N1", -1), ("N2", 1)):
        for d in (-0.07, 0.07):
            c.circle((at[k][0] - s * (-0.03) + d, at[k][1] - 0.36), 0.035, n=12, fill=MARK, color=MARK, width=0.3)
    c.text((x, 0.4), STRUT + "free", color="mutedtext")

    x, y, s = 6.35, 2.95, 1.12
    ring = [(x + s * math.sin(math.radians(180 + 72 * k)), y + s * math.cos(math.radians(180 + 72 * k))) for k in range(5)]
    for k in range(5):
        plain(c, ring[k], ring[(k + 1) % 5], 0.36 if k == 0 else 0.27, 0.36 if k == 4 else 0.27)
    centre(c, ring[0], "Co", 0.34)
    for k, w, side in ((1, r"\mathrm{H_2N}", -0.2), (2, r"\mathrm{H_2C}", -0.2), (3, r"\mathrm{CH_2}", 0.2), (4, r"\mathrm{NH_2}", 0.2)):
        c.label((ring[k][0] + side, ring[k][1]), w, pos="center", color=N_BLUE if k in (1, 4) else "ink")
    c.text((x, 0.4), STRUT + "a ring of five", color="mutedtext")

    x, y, s, r = 10.95, 3.05, 1.28, 0.27
    six = places(x, y, s)
    pairs = ((0, 4), (5, 2), (3, 1))
    assert sorted(k for p in pairs for k in p) == list(range(6)) and all(ACROSS[a] != b for a, b in pairs)
    bow = 0.36
    for a, b in pairs:
        (p, q), (u, v) = six[a], six[b]
        d = math.dist(six[a], six[b])
        nx, ny = (v - q) / d, -(u - p) / d
        if (nx * ((p + u) / 2 - x) + ny * ((q + v) / 2 - y)) < 0:
            nx, ny = -nx, -ny
        pts = []
        for k in range(21):
            t = k / 20
            pts.append((p + t * (u - p) + 4 * bow * t * (1 - t) * nx, q + t * (v - q) + 4 * bow * t * (1 - t) * ny))
        c.path(pts, color=MARK, width=2.0)
    for k in (4, 5):
        hashed(c, (x, y), six[k], 0.3, r)
        ball(c, six[k], "NH3", r, False)
    for k in (0, 1):
        plain(c, (x, y), six[k], 0.3, r)
    centre(c, (x, y), "Co")
    for k in (2, 3):
        wedge(c, (x, y), six[k], 0.3, r)
    for k in range(6):
        ball(c, six[k], "NH3", r, False)
        c.label(six[k], r"\mathrm{N}", pos="center", size="footnotesize", tick=True)
    brackets(c, x, y, "3+", w=1.75, h=1.75)
    c.text((x, 0.4), STRUT + "three ligands, six neighbours", color="mutedtext", size="footnotesize")

"""M2, Chapter 7, fig:rtb-reading. The bands of silicon from plane waves and three form factors (zhu2026), with five things to find."""

import itertools

from _m2_bands import ANTI, BACK, BAND, FULL, FULLC, figure, np, page, pl, say, tint

RY, CELL = 13.605693, 5.43 / 0.529177
G = [g for g in itertools.product(range(-7, 8), repeat=3) if len({x % 2 for x in g}) == 1 and sum(x * x for x in g) <= 21]


def bands(points):
    """Eight bands in eV at points given in units of 2 pi / a, by the method of Cohen and Bergstresser with the numbers of zhu2026."""
    g = np.array(G)
    d = g[:, None] - g[None]
    q = (d**2).sum(-1)
    v = np.select([q == 3, q == 8, q == 11], [-0.21, 0.04, 0.08], 0.0) * np.cos(np.pi * d.sum(-1) / 4)
    return np.array([np.linalg.eigvalsh(v + np.diag(((g + np.array(k)) ** 2).sum(1) * (2 * np.pi / CELL) ** 2))[:8] * RY for k in points])


L = [(0.5 * (1 - t),) * 3 for t in np.linspace(0, 1, 31)]
X = [(float(t), 0.0, 0.0) for t in np.linspace(0, 1, 41)]
LEFT, RIGHT = bands(L), bands(X)
TOP = RIGHT[0, 3]
LEFT, RIGHT = LEFT - TOP, RIGHT - TOP
LOW = int(RIGHT[:, 4].argmin())
GAP = float(RIGHT[LOW, 4])
assert round(GAP, 2) == 0.82 and round(LOW / 40, 2) == 0.85 and RIGHT[:, 3].max() < 1e-9 and LEFT[:, 3].max() < 1e-9 and LEFT[:, 4].min() > GAP
assert -12.7 < LEFT.min() < -12.5


@figure("m2-07-reading-a-band-picture", size=(FULL, 3.6), kind="graph",
        alt="A printed band picture of silicon: many curves of energy in electronvolts, from minus 13 to 6, over an axis with the letters L, Gamma and X. The curves below zero are "
            "dark and filled, those above are violet and empty. A pale stripe between them is the gap. Five numbered marks point at the energy axis, the letters, the gap, the "
            "highest filled place at Gamma and the lowest empty place near X.")
def reading(c):
    page(c, FULL, 3.6)
    w = np.sqrt(3) / 2
    f = pl.Frame(c, (-w, 1), (-13.5, 6), box=(1.6, 1.1, 8.0, 8.3))
    x0, x1, y0, y1 = f(-w, 0)[0], f(1, 0)[0], f(0, -13.5)[1], f(0, 6)[1]
    c.polygon([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], color="ink", width=0.9)
    c.polygon([f(-w, 0), f(1, 0), f(1, GAP), f(-w, GAP)], color=None, fill=tint(ANTI, 0.75), layer=BACK)
    c.segment((f(0, 0)[0], y0), (f(0, 0)[0], y1), color="muted", width=0.7)
    for v in (-12, -9, -6, -3, 0, 3, 6):
        c.segment((x0 - 0.08, f(0, v)[1]), (x0, f(0, v)[1]), color="ink", width=0.8)
        c.text((x0 - 0.1, f(0, v)[1]), str(v).replace("-", "\N{MINUS SIGN}"), pos="left", gap=2)
    for data, xs in ((LEFT, np.linspace(-w, 0, 31)), (RIGHT, np.linspace(0, 1, 41))):
        for b in range(8):
            pts = [f(x, e) for x, e in zip(xs, data[:, b], strict=True) if e <= 6]
            if len(pts) > 1:
                c.path(pts, color=FULLC if b < 4 else BAND, width=1.8 if b < 4 else 1.4)
    for x, name in ((-w, "L"), (0, r"\Gamma"), (1, "X")):
        c.label((f(x, 0)[0], y0), name, pos="below", gap=5)
    hi, lo = f(0, 0), f(LOW / 40, GAP)
    c.point(hi, color=FULLC, r=3)
    c.point(lo, color=BAND, r=3)
    c.text((0.35, 8.65), r"\strut energy in eV", pos="right", gap=0)
    for n, y, words, to in ((1, 7.9, ("energy, zero at the", "top of the filled part"), None), (5, 6.65, ("lowest empty place",), lo),
                            (4, 5.75, ("highest filled place",), hi), (3, 4.85, ("the pale stripe: the gap",), None),
                            (2, 1.2, ("letters: names of waves", "on the map of $k$"), None)):
        c.circle((8.75, y), 0.23, color="ink", width=0.8, fill="white")
        c.text((8.75, y), str(n), pos="center")
        say(c, 9.1, y, *words, pos="right")
        if to is not None:
            c.path([(8.5, y), (to[0] + 0.12, to[1] + 0.02)], color="ink", width=0.8, arrow="->")

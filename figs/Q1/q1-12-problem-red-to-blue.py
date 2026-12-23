"""Q1, Chapter 12, fig:huc-problem-red-to-blue. Rings in a row, their gaps, and the colours of light that the eye can see."""

from _q1_12 import BACK, FULL, H, STRUT, math, np, page, ring, solve, sticks

from chb.figlib import figure

COLOURS = "real"
GAPS = {3: 0.828, 4: 0.590, 5: 0.439}


def row(n):
    """Atoms and bonds of n hexagons in a row, the middle at the origin."""
    pts, bonds = [], set()
    for k in range(n):
        ids = []
        for a in range(6):
            q = ((2 * k - n + 1) * H + math.cos(math.radians(90 + 60 * a)), math.sin(math.radians(90 + 60 * a)))
            j = next((i for i, p in enumerate(pts) if math.dist(p, q) < 1e-6), None)
            if j is None:
                pts.append(q)
                j = len(pts) - 1
            ids.append(j)
        bonds |= {tuple(sorted((ids[a], ids[b]))) for a, b in ring(6)}
    return pts, sorted(bonds)


def light(nm):
    """A screen colour for one wavelength, by straight pieces."""
    k = (380, 440, 490, 510, 580, 645, 750)
    rgb = [np.interp(nm, k, v) for v in ((0.45, 0, 0, 0, 1, 1, 0.55), (0, 0, 1, 1, 1, 0, 0), (0.75, 1, 1, 0, 0, 0, 0))]
    return "#" + "".join(f"{round(255 * (0.12 + 0.83 * v)):02X}" for v in rgb)


@figure("q1-12-problem-red-to-blue", size=(FULL, 3.1), kind="structure",
        alt="Frames of three, four and five hexagons in a row, with the gaps 0.828, 0.590 and 0.439 in units of beta. Under them a band with the colours of visible light from violet at 400 to red at 700 "
            "nanometres.")
def acenes(c):
    page(c, FULL, 3.1)
    s = 0.56
    for i, (n, gap) in enumerate(GAPS.items()):
        pts, bonds = row(n)
        x = solve(len(pts), bonds)[0]
        half = len(pts) // 2
        assert len(pts) == 4 * n + 2 and round(x[half - 1] - x[half], 3) == gap, x[half - 1] - x[half]
        x0, y = (2.1, 6.2, 10.85)[i], 6.1
        sticks(c, [(x0 + s * a, y + s * b) for a, b in pts], bonds, width=1.5)
        c.text((x0, 7.25), STRUT + ("three rings", "four rings", "five rings")[i])
        c.label((x0, 4.95), rf"\text{{gap}} = {gap:.3f}\,|\beta|", pos="center", tick=True)
    a, b, y0, y1 = 1.0, 12.5, 1.55, 3.1
    at = lambda nm: a + (b - a) * (nm - 350) / 400
    for nm in range(400, 700, 4):
        c.polygon([(at(nm), y0), (at(nm + 4.6), y0), (at(nm + 4.6), y1), (at(nm), y1)], color=None, fill=light(nm + 2), layer=BACK)
    c.polygon([(a, y0), (b, y0), (b, y1), (a, y1)], color="ink", width=0.9)
    for nm in range(350, 751, 50):
        c.segment((at(nm), y0 - 0.12), (at(nm), y0), color="ink", width=0.8)
        c.label((at(nm), y0 - 0.35), str(nm), pos="center", size="footnotesize", tick=True)
    c.text((6.75, 0.55), STRUT + "wavelength in nm", size="footnotesize")
    c.text((6.75, 3.45), STRUT + "the light that you can see", size="footnotesize", color="muted")

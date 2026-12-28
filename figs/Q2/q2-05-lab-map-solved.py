"""Q2, Chapter 5, fig:sad-lab-solved. The land of the paper lab with its lines, its valleys, passes and peak, and the ways down."""
from _q2_05 import FULL, HYBRID, PASS, SHEET, SHEET_PASSES, SHEET_PEAK, STRUT, figure, frame, lines, np, page, pl, sheet


def grad(p, d=1e-4):
    return np.array([sheet(p[0] + d, p[1]) - sheet(p[0] - d, p[1]), sheet(p[0], p[1] + d) - sheet(p[0], p[1] - d)]) / 2 / d


def way(p, side):
    a, d = np.array(p), 1e-3
    b = np.array([(grad(a + e) - grad(a - e)) / 2 / d for e in np.eye(2) * d])
    val, vec = np.linalg.eigh((b + b.T) / 2)
    assert val[0] < 0 < val[1] and np.abs(grad(a)).max() < 0.4
    out = [a, a + side * 0.15 * vec[:, 0]]
    while len(out) < 400:
        g = grad(out[-1])
        q = out[-1] - 0.03 * g / np.linalg.norm(g)
        if sheet(*q) >= sheet(*out[-1]):
            break
        out.append(q)
    return np.array(out)


@figure("q2-05-lab-map-solved", size=(FULL, 3.6), kind="graph",
        alt="The land of the lab as a map with lines, one for each ten metres. Three circles mark valleys of 11, 16 and 20 metres, three crosses mark passes of 50, 46 and 68 metres, and a triangle in the middle marks a peak of 76 metres. From each cross a thick line runs down on both sides into two different valleys.")
def chart(c):
    page(c, FULL, 3.6)
    f = frame(c, (0, 9), (0, 9), (1.0, 0.35, 10.6, 8.55))
    for z in range(20, 110, 10):
        for p in pl.contour(sheet, (0, 9, 0, 9), z, n=130):
            c.path(f.pts(p[:, 0], p[:, 1]), color="#93A4C8", width=1.1 if z % 50 == 0 else 0.7)
    for name, p in SHEET_PASSES.items():
        ends = []
        for side in (1, -1):
            w = way(p, side)
            c.path(f.pts(w[:, 0], w[:, 1]), color=PASS, width=2.0)
            ends.append(min(SHEET, key=lambda k: np.hypot(*(w[-1] - SHEET[k]))))
        assert set(ends) == set(name)
    said = {"P": "11 m", "Q": "16 m", "R": "20 m", "PQ": "50 m", "QR": "46 m", "PR": "68 m"}
    for k, p in SHEET.items():
        q = f(*p)
        c.circle(q, 0.13, color=HYBRID, fill="white", width=1.8)
        c.text(q + (0.0, -0.47 if k == "R" else 0.45), STRUT + said[k], gap=0, size="footnotesize", halo=True)
        assert abs(sheet(*p) - float(said[k][:2])) < 0.5
    for k, p in SHEET_PASSES.items():
        q = f(*p)
        for s in (1, -1):
            c.segment(q + (-0.13, -0.13 * s), q + (0.13, 0.13 * s), color="ink", width=2.0)
        c.text(q + {"PQ": (0, 0.5), "QR": (0.34, 0.0), "PR": (-0.3, -0.1)}[k], STRUT + said[k], pos={"PQ": "center", "QR": "right", "PR": "left"}[k], gap=0, size="footnotesize", halo=True)
        assert abs(sheet(*p) - float(said[k][:2])) < 0.5
    q = f(*SHEET_PEAK)
    c.polygon([q + (-0.17, -0.12), q + (0.17, -0.12), q + (0, 0.19)], color="ink", fill="ink", width=0.8)
    c.text(q + (0, 0.42), STRUT + "76 m", gap=0, size="footnotesize", halo=True)
    assert abs(sheet(*SHEET_PEAK) - 76) < 0.5
    c.polygon([f(0, 0), f(9, 0), f(9, 9), f(0, 9)], color="ink", width=0.8)
    for i in range(10):
        c.text(f(i, 9) + (0, 0.3), chr(65 + i), size="footnotesize", color="muted")
        c.text(f(0, 9 - i) + (-0.2, 0), str(i + 1), pos="left", gap=0, size="footnotesize", color="muted")
    for y, words in ((7.6, ("circle:", "valley")), (6.2, ("cross:", "pass")), (4.8, ("triangle:", "peak")), (3.4, ("thick line:", "way down"))):
        lines(c, 11.0, y, *words, pos="right")

"""Q2, Chapter 4, fig:min-surface-in-space. The test surface of Müller and Brown as a land in space. The moving twin is interactive/test-surface-in-space."""
from _q2_04 import FULL, STRUT, Camera, figure, height, np, page, tint

XR, YR, NX, NY, TOP = (-1.65, 1.25), (-0.25, 2.0), 59, 46, 30.0
CAMERA = Camera(azimuth=-62, elevation=56)


def place(x, y, z):
    """The point of the page for a place and its height, cut off at the top."""
    p = np.asarray(CAMERA.project(np.array([2.2 * (x + 0.2), 2.2 * (y - 0.8), 0.011 * min(z, TOP)])), float)
    return np.array([6.6, 3.85]) + 1.24 * p[:2]


@figure("q2-04-test-surface-in-space", size=(FULL, 3.0), kind="graph",
        alt="The test surface as a land in space, seen from above and from the front. A long deep valley lies at the back on the left. In front on the right is a second valley, and a shallow one lies between them. The high land is cut off flat.")
def chart(c):
    page(c, FULL, 3.0)
    xs, ys = np.linspace(*XR, NX), np.linspace(*YR, NY)
    z = np.array([[height(x, y) for x in xs] for y in ys])
    cells = []
    for j in range(NY - 1):
        for i in range(NX - 1):
            q = [(xs[a], ys[b], z[b, a]) for a, b in ((i, j), (i + 1, j), (i + 1, j + 1), (i, j + 1))]
            m = sum(v[2] for v in q) / 4
            p = [2.2 * (np.mean([v[0] for v in q]) + 0.2), 2.2 * (np.mean([v[1] for v in q]) - 0.8), 0.011 * min(m, TOP)]
            cells.append((float(np.asarray(CAMERA.depth(np.array(p)))), m, [place(*v) for v in q]))
    for _, m, q in sorted(cells, key=lambda t: t[0]):
        k = (max(-147, min(m, TOP)) + 147) / (TOP + 147)
        color = tint("#1E3A8A", 0.1 + 0.8 * k)
        c.polygon(q, color=tint("#1E3A8A", 0.05 + 0.65 * k), fill=color, width=0.25)
    for name, x, y, dx, dy in (("left valley", -0.558, 1.442, -3.6, 0.6), ("middle valley", -0.05, 0.467, -4.4, -0.7), ("right valley", 0.6235, 0.028, 3.2, -0.2)):
        p = place(x, y, height(x, y))
        c.point(p, color="white", r=2.2)
        c.path([p, p + (0.8 * dx, 0.86 * dy)], color="ink", width=0.8)
        c.text(p + (dx, dy), STRUT + name, gap=0, halo=True)

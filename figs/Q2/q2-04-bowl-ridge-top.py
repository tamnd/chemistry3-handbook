"""Q2, Chapter 4, fig:min-bowl-ridge-top. Three small lands with slope zero in the middle: a bowl, a pass and a top."""
from _q2_04 import BAD, FULL, GOOD, STRUT, Camera, figure, lines, np, page, tint

CAMERA = Camera(azimuth=-58, elevation=28)


def land(c, at, a, b, color, k=1.25, n=16):
    def place(x, y):
        return at + k * np.asarray(CAMERA.project(np.array([x, y, 0.55 * (a * x * x + b * y * y)])))[:2]
    t = np.linspace(-1, 1, n + 1)
    cells = []
    for i in range(n):
        for j in range(n):
            q = [(t[i + p], t[j + r]) for p, r in ((0, 0), (1, 0), (1, 1), (0, 1))]
            x, y = np.mean(q, axis=0)
            z = 0.55 * (a * x * x + b * y * y)
            cells.append((float(CAMERA.depth(np.array([x, y, z]))), z, [place(*v) for v in q]))
    for _, z, q in sorted(cells, key=lambda s: s[0]):
        c.polygon(q, color=tint(color, 0.35), fill=tint(color, 0.62 + 0.25 * z), width=0.3)
    for way, bend in (((1, 0), a), ((0, 1), b)):
        s = np.linspace(-1, 1, 30)
        c.path([place(u * way[0], u * way[1]) for u in s], color=GOOD if bend > 0 else BAD, width=2.0)
    c.point(place(0, 0), color="ink", r=2.6)


@figure("q2-04-bowl-ridge-top", size=(FULL, 2.2), kind="graph",
        alt="Three small curved lands in space with a black point in the middle. The first one is a bowl, and both lines through the point go up, green. The second one is a pass, and one line goes up, green, and one goes down, red. The third one is a top, and both lines go down, red.")
def chart(c):
    page(c, FULL, 2.2)
    for i, (a, b, name, words) in enumerate(((1, 1, "minimum", "curvatures + and +"), (1, -1, "pass", "curvatures + and −"), (-1, -1, "top", "curvatures − and −"))):
        x = 2.3 + 4.45 * i
        land(c, np.array([x, 3.35 - 0.3 * (a + b) / 2]), a, b, "#3B82F6")
        lines(c, x, 0.85, name)
        lines(c, x, 0.4, words, color="muted")

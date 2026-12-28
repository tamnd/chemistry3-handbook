"""Q2, Chapter 5, fig:sad-check-belongs. An invented land with three valleys, two passes and the ways down from them."""
from _q2_05 import BACK, FULL, PASS, STRUT, figure, frame, np, page, pl, tint

WELLS = ((-1.55, -0.1, 1.0, 0.55), (1.5, -0.05, 1.0, 0.55), (-0.05, 1.35, 0.85, 0.5))      # x, y, depth, width


def f0(x, y):
    e = 0.05 * (x * x + y * y)
    for a, b, d, w in WELLS:
        e -= d * np.exp(-((x - a) ** 2 + (y - b) ** 2) / (2 * w * w))
    e += 0.7 * np.exp(-((x - 0.1) / 0.7) ** 2 - ((y + 0.1) / 0.4) ** 2)       # a wall between P and Q
    e += 0.7 * np.exp(-((x - 0.85) / 0.5) ** 2 - ((y - 0.7) / 0.5) ** 2)      # a peak between Q and R
    return e


def slope(p, h=1e-5):
    return np.array([(f0(p[0] + h, p[1]) - f0(p[0] - h, p[1])) / (2 * h), (f0(p[0], p[1] + h) - f0(p[0], p[1] - h)) / (2 * h)])


def bend(p, h=1e-4):
    a = np.array([(slope(p + v) - slope(p - v)) / (2 * h) for v in (np.array([h, 0]), np.array([0, h]))])
    return np.linalg.eigh((a + a.T) / 2)


def search(p):
    for _ in range(500):
        g = slope(p)
        b, v = bend(p)
        s = v[:, 0] * (v[:, 0] @ g) / abs(b[0]) - v[:, 1] * (v[:, 1] @ g) / abs(b[1])
        n = np.linalg.norm(s)
        p = p + s * min(1, 0.05 / n)
        if np.linalg.norm(slope(p)) < 1e-8:
            return p
    raise SystemExit("no pass")


def run(p, side):
    _, v = bend(p)
    d = v[:, 0] * (1 if v[0, 0] > 0 else -1)
    out = [p, p + side * 0.02 * d]
    while (np.linalg.norm(slope(out[-1])) > 0.03 or len(out) < 40) and len(out) < 900:
        g = slope(out[-1])
        half = out[-1] - 0.01 * g / np.linalg.norm(g)
        g = slope(half)
        out.append(out[-1] - 0.02 * g / np.linalg.norm(g))
    return out


@figure("q2-05-check-does-it-belong", size=(FULL, 3.2), kind="graph",
        alt="An invented map with three valleys: P at the left, Q at the right and R above between them. The pass Y stands higher up at the left, and its ways down lead to P and to R. The pass X stands far down at the lower edge, and its ways down lead to P and to Q.")
def chart(c):
    page(c, FULL, 3.2)
    xr, yr = (-2.5, 2.5), (-1.55, 2.05)
    f = frame(c, xr, yr, (1.4, 0.3, 11.95, 7.9))
    zs = np.linspace(-1.15, 0.35, 16)
    for z in zs[::-1]:
        k = (z - zs[0]) / (zs[-1] - zs[0])
        for p in pl.contour(f0, (*xr, *yr), z, n=110):
            shut = len(p) > 3 and np.allclose(p[0], p[-1]) and f0(*p[:-1].mean(axis=0)) < z
            c.path(f.pts(p[:, 0], p[:, 1]), color=tint("#1E3A8A", 0.15 + 0.6 * k), width=0.6, layer=BACK, closed=shut, fill=tint("#93C5FD", 0.35 + 0.6 * k) if shut and z < -0.3 else None)
    c.polygon([f(xr[0], yr[0]), f(xr[1], yr[0]), f(xr[1], yr[1]), f(xr[0], yr[1])], color="ink", width=0.8)
    names = dict(zip("PQR", (np.array(w[:2]) for w in WELLS), strict=True))
    ends = {}
    for name, start in (("X", (0.0, -0.9)), ("Y", (-0.73, 0.63))):
        p = search(np.array(start))
        b, _ = bend(p)
        assert b[0] < 0 < b[1]
        for side in (-1, 1):
            way = run(p, side)
            ends[name, side] = min(names, key=lambda k: float(np.hypot(*(names[k] - way[-1]))))
            c.path([f(*q) for q in way], color=PASS, width=2.2)
        c.point(f(*p), color="ink", r=3.4)
        c.text(f(*p) + (0.0, 0.42), STRUT + name, gap=0, halo=True)
    assert ends == {("X", -1): "P", ("X", 1): "Q", ("Y", -1): "P", ("Y", 1): "R"}, ends
    for name, p in names.items():
        c.text(f(*p), STRUT + name, gap=0, halo=True)

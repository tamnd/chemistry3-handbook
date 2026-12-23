"""Q1, Chapter 2, fig:box-two-wells-share. Two wells of 0.5 nm with a wall of 0.2 nm between them, and the walls 5 eV high."""

from _q1_02 import FULL, HBAR2, INK, POTENTIAL, TOTAL, WALL, block, frame, math, np, page, soft_levels, text, upright, wave

from chb.figlib import figure

H = 2.8
W, D, V = 0.5, 0.2, 5.0
ONE = soft_levels(W, V)[0][0]


def state(even):
    """Energy and function of the lowest state with an even or an odd function: middle wall, well, outer wall."""
    def parts(e):
        k, q = math.sqrt(e / HBAR2), math.sqrt((V - e) / HBAR2)
        a = D / 2
        y, s = (math.cosh(q * a), q * math.sinh(q * a)) if even else (math.sinh(q * a), q * math.cosh(q * a))
        end = y * math.cos(k * W) + s / k * math.sin(k * W)
        slope = -y * k * math.sin(k * W) + s * math.cos(k * W)
        return k, q, y, s, end, slope

    def miss(e):
        k, q, y, s, end, slope = parts(e)
        return slope + q * end

    a, b = 0.3, 0.3
    while miss(a) * miss(b) > 0:
        b += 0.01
    a = b - 0.01
    for _ in range(60):
        m = (a + b) / 2
        a, b = (a, m) if miss(a) * miss(m) <= 0 else (m, b)
    k, q, y, s, end, _ = parts(a)

    def f(x):
        u = abs(x)
        if u < D / 2:
            v = math.cosh(q * u) if even else math.sinh(q * u)
        elif u < D / 2 + W:
            z = u - D / 2
            v = y * math.cos(k * z) + s / k * math.sin(k * z)
        else:
            v = end * math.exp(-q * (u - D / 2 - W))
        return v if even or x <= 0 else -v      # the first hill is positive

    xs = np.linspace(-1.1, 1.1, 441)
    top = max(abs(f(x)) for x in xs)
    return a, [(x, f(x) / top) for x in xs]


LOW, HIGH = state(True), state(False)
assert (round(ONE, 3), round(LOW[0], 3), round(HIGH[0], 3)) == (0.814, 0.766, 0.859)


@figure("q1-02-two-wells-share", size=(FULL, H), kind="graph",
        alt="The same two wells twice, each 0.5 nanometres wide with a wall of 0.2 nanometres between them. Left, a level at 0.766 electronvolts: the function is positive in both wells and does not reach zero between them. "
            "Right, a level at 0.859: the function is positive in the left well, negative in the right one, and zero in the middle. In the middle of the picture a small scale of energy shows both levels and a dashed line at 0.814 between them.")
def share(c):
    page(c, FULL, H)
    for x0, (e, pts), name in ((0.3, LOW, "same sign"), (9.0, HIGH, "opposite sign")):
        f = frame(c, (-1.0, 1.0), (0, 5), (x0, 0.8, x0 + 4.2, 6.6))
        y0, y5 = f(0, 0)[1], f(0, 5)[1]
        edges = (-1.0, -0.6, -0.1, 0.1, 0.6, 1.0)
        for a, b in (edges[:2], edges[2:4], edges[4:]):
            block(c, f(a, 0)[0], y0, f(b, 0)[0], y5, k=0.88)
        c.path([f(-1, 5), f(-0.6, 5), f(-0.6, 0), f(-0.1, 0), f(-0.1, 5), f(0.1, 5), f(0.1, 0), f(0.6, 0), f(0.6, 5), f(1, 5)], color=POTENTIAL, width=1.4)
        base = y0 + 2.6
        c.segment((f(-1, 0)[0], base), (f(1, 0)[0], base), color=INK, width=0.6)
        wave(c, [(f(x, 0)[0], base + 1.6 * v) for x, v in pts if abs(x) <= 1], base)
        text(c, *f(0, 0), name, INK, "below", gap=6)
    g = frame(c, (0, 1), (0.74, 0.88), (6.0, 1.3, 7.6, 5.4))
    upright(c, g, (0.75, 0.80, 0.85), grid=False, over=0.25)
    for e, w, d in ((LOW[0], 1.8, "solid"), (HIGH[0], 1.8, "solid"), (ONE, 0.8, "dashed")):
        c.segment(g(0.15, e), g(1, e), color=TOTAL if w > 1 else WALL, width=w, dash=d)
        text(c, *g(1, e), f"{e:.3f}", INK, "right", gap=3)

"""T2, Chapter 6, the pictures of the beds: the crooked ways, the two parts, the small grain, the empty room, and the bed that floats."""

from _t2_06 import (AMBER, BACK, BLUE, ETA, FULL, G, GREEN, GREY, HEAT, RHO, ROSE, SAND, bed, dot, flux, graph, grains, heap, math, page, random, rect,
                    says, ten, tint, words)

from chb.figlib import figure

LOG = math.log10
D, EPS, SOLID = 0.5e-3, 0.42, 2650.0                                    # the sand that floats: 0.5 mm, 0.42 empty
WEIGHT = (1 - EPS) * (SOLID - RHO) * G / 1e3                           # kPa for 1 m of bed


def lift(u):
    """(pressure in kPa below 1 m of sand, height in m) at the speed u in m/s."""
    push = sum(bed(u, D, EPS)) / 1e3
    if push <= WEIGHT:
        return push, 1.0
    lo, hi = EPS, 0.99
    for _ in range(60):
        e = (lo + hi) / 2
        lo, hi = (e, hi) if sum(bed(u, D, e)) > (1 - e) * (SOLID - RHO) * G else (lo, e)
    return WEIGHT, (1 - EPS) / (1 - lo)


@figure("t2-06-grains-and-ways", size=(FULL, 2.9), kind="particles",
        alt="On the left a bed of round grains with three crooked ways of water between them. On the right the model: a bundle of thin straight pipes. The "
            "grain has the size d, the thin pipe has a smaller width.")
def ways(c):
    page(c, FULL, 2.9)
    x0, y0, r, n = 0.8, 1.2, 0.50, 5
    rect(c, x0, y0, x0 + 5.6, y0 + 4.9, colour=None, fill=BLUE, k=0.86, width=0, layer=BACK)
    rng = random.Random(8)
    s = 1.11                                                           # the way from one middle to the next in a row
    for row in range(n):
        for k in range(5):
            x = x0 + 0.53 + (row % 2) * s / 2 + k * s
            if x + 0.44 > x0 + 5.6:
                continue
            q = r * rng.uniform(0.84, 0.98)
            c.circle((x, y0 + 0.5 + row * 0.965), q, n=40, fill=tint(SAND, 0.55), color=SAND, width=0.8)
    for k in (0, 2, 3):
        pts = []
        base = x0 + 0.53 + s * k + s / 2
        for t in range(71):
            y = y0 + 5.15 - 5.5 * t / 70
            pts.append((base + 0.0 + (s / 4) * math.cos(math.pi * (y - y0 - 0.5) / 0.965) - s / 4, y))
        c.path(pts, color=BLUE, width=1.8, arrow="->")
    words(c, x0 + 2.8, 6.75, "a real bed")
    words(c, x0 + 2.8, 0.35, "narrow, wide, narrow, wide")
    x1 = 7.6
    w, gap = 0.36, 0.34
    rect(c, x1, y0, x1 + 5.0, y0 + 4.9, colour=GREY, fill=SAND, k=0.72, width=0.8, layer=BACK)
    for k in range(7):
        a = x1 + 0.23 + k * (w + gap)
        rect(c, a, y0, a + w, y0 + 4.9, colour=SAND, fill=BLUE, k=0.80, width=0.7)
        if k % 2 == 0:
            c.arrow((a + w / 2, y0 + 4.95), (a + w / 2, y0 - 0.25), color=BLUE, width=1.6)
    words(c, x1 + 2.5, 6.75, "the model")
    words(c, x1 + 2.5, 0.35, "the same room, the same wall")


@figure("t2-06-ergun-two-parts", size=(FULL, 3.1), kind="graph",
        alt="Pressure for one metre of bed against the speed, both in powers of ten. The first part is a straight line, the second one is steeper. They cross at "
            "5.2 centimetres in a second. The sum follows the first line on the left and the second one on the right.")
def two(c):
    page(c, FULL, 3.1)
    g = graph(c, (1.8, 1.4, 9.9, 6.7), (-1, 3), (-2, 3.3), [-1, 0, 1, 2, 3], [-2, -1, 0, 1, 2, 3], "speed $u_0$ in mm/s", "pressure for 1 m in kPa",
              xticklabels=[ten(k) for k in (-1, 0, 1, 2, 3)], yticklabels=[ten(k) for k in (-2, -1, 0, 1, 2, 3)])
    us = [-1 + 4 * k / 80 for k in range(81)]
    part = lambda i: [(u, LOG(bed(10**u / 1e3, 1e-3)[i] / 1e3)) for u in us]   # noqa: E731
    c.path([g(a, b) for a, b in part(0)], color=AMBER, width=1.3, dash="dashed")
    c.path([g(a, b) for a, b in part(1) if -2 < b < 3.3], color=GREEN, width=1.3, dash="dashed")
    c.path([g(u, LOG(sum(bed(10**u / 1e3, 1e-3)) / 1e3)) for u in us if u < 2.57], color=BLUE, width=2.2)
    cut = 150 * ETA * 0.6 / 1.75 / RHO / 1e-3
    assert round(100 * cut, 1) == 5.2
    y = LOG(bed(cut, 1e-3)[0] / 1e3)
    dot(c, *g(LOG(cut * 1e3), y), 0.11)
    words(c, *g(1.82, 1.42), "5 cm/s", pos="right")
    words(c, 10.1, g(0, 2.05)[1], ["first part:", "viscosity"], pos="right", colour=AMBER)
    words(c, *g(2.6, 3.15), "the sum", pos="right", colour=BLUE)
    words(c, *g(1.25, -0.7), ["second part:", "density"], pos="right", colour=GREEN)
    says(c, 13.2, 0.25, "computed")


@figure("t2-06-small-grain-large-price", size=(FULL, 3.0), kind="graph",
        alt="Pressure for one metre of bed at 5 millimetres in a second against the size of the grain, both in powers of ten. It falls from about 420 "
            "kilopascals at 0.1 millimetres to 4.6 at 1 millimetre and 0.25 at 5.")
def small(c):
    page(c, FULL, 3.0)
    g = graph(c, (1.8, 1.4, 9.9, 6.4), (-1, 1.3), (-2, 3), [-1, LOG(0.2), LOG(0.5), 0, LOG(2), LOG(5), 1], [-2, -1, 0, 1, 2, 3], "size of the grain in mm",
              "pressure for 1 m in kPa", xticklabels=["0.1", "0.2", "0.5", "1", "2", "5", "10"], yticklabels=[ten(k) for k in (-2, -1, 0, 1, 2, 3)])
    f = lambda d: sum(bed(5e-3, d / 1e3)) / 1e3                        # noqa: E731
    c.path([g(-1 + 2.3 * k / 60, LOG(f(10 ** (-1 + 2.3 * k / 60)))) for k in range(61)], color=BLUE, width=2.0)
    for d in (0.5, 1, 5):
        dot(c, *g(LOG(d), LOG(f(d))), 0.1, BLUE)
        words(c, g(LOG(d), 0)[0] + 0.15, g(0, LOG(f(d)))[1] + 0.3, f"{f(d):.3g}", pos="right", colour=BLUE)
    words(c, 7.6, 5.6, ["half the grain,", "four times the price"], colour=ROSE)
    y = 3.5
    for x, r in ((10.8, 0.12), (12.2, 0.24)):
        grains(c, heap(x - 0.5, y - 0.55, x + 0.52, y + 0.6, r, 2))
    says(c, 13.2, 0.25, "computed")


@figure("t2-06-void-matters", size=(FULL, 2.9), kind="graph",
        alt="The pressure of a bed against the share of the empty room, compared with 0.40. The curve falls steeply: 5 times at 0.26, 1.75 times at 0.35, 1 at "
            "0.40 and 0.36 at 0.50.")
def void(c):
    page(c, FULL, 2.9)
    g = graph(c, (1.6, 1.4, 9.4, 6.2), (0.25, 0.55), (0, 6), [0.25, 0.30, 0.35, 0.40, 0.45, 0.50], [0, 1, 2, 3, 4, 5, 6], "share of the empty room $\\varepsilon$",
              "times the pressure at 0.40")
    f = lambda e: (1 - e) ** 2 / e**3 / (0.36 / 0.064)                  # noqa: E731
    c.path([g(0.25 + 0.30 * k / 60, f(0.25 + 0.30 * k / 60)) for k in range(61) if f(0.25 + 0.30 * k / 60) <= 6], color=BLUE, width=2.0)
    for e in (0.35, 0.40, 0.50):
        dot(c, *g(e, f(e)), 0.1, BLUE)
        words(c, g(e, 0)[0] + 0.12, g(0, f(e))[1] + 0.32, f"{f(e):.2f}" if e != 0.40 else "1", pos="right", colour=BLUE)
    for x, l in ((10.7, 1.0), (12.3, 1.22)):
        rect(c, x - 0.62, 3.0, x + 0.62, 5.2, colour="ink", fill=BLUE, k=0.86, width=1.0, layer=BACK)
        grains(c, heap(x - 0.6, 3.02, x + 0.6, 5.1, 0.15, 5, l, 0.0 if l == 1 else 0.3))
    words(c, 10.7, 2.55, "dense")
    words(c, 12.3, 2.55, "loose")
    says(c, 13.2, 0.25, "computed")


def vessel(c, x, height, seed, name, u):
    """A vessel with sand; `height` is the height of the bed as a share of the bed at rest."""
    y0, y1, w = 1.3, 6.3, 0.62
    rect(c, x - w, y0, x + w, y1, colour=None, fill=BLUE, k=0.88, width=0, layer=BACK)
    for s in (-1, 1):
        c.segment((x + s * w, y0 - 0.3), (x + s * w, y1), color="ink", width=1.3)
    c.segment((x - w, y0), (x + w, y0), color=GREY, width=1.6, dash="dashed")
    rng, r, n = random.Random(seed), 0.115, 5
    rows = 10
    for k in range(rows):
        for j in range(n - k % 2):
            jit = 0.0 if height == 1 else 0.05
            c.circle((x - w + 0.13 + (k % 2) * 0.12 + 0.245 * j + rng.uniform(-jit, jit) * (0 if j in (0, n - 1) else 1),
                      y0 + 0.13 + 0.205 * k * height + rng.uniform(0, jit)), r, n=24, fill=tint(SAND, 0.5), color=SAND, width=0.5)
    if u:
        c.arrow((x, 0.5), (x, 0.5 + u), color=BLUE, width=1.8)
    words(c, x, 6.65, name)


@figure("t2-06-bed-lifts", size=(FULL, 3.0), kind="graph",
        alt="The pressure below a bed of sand against the speed of the water from below. It rises to 9.4 kilopascals at 3.3 millimetres in a second and then stays. "
            "Beside it two vessels: in the first the sand lies, in the second it floats and the bed is higher.")
def lifts(c):
    page(c, FULL, 3.0)
    g = graph(c, (1.5, 1.4, 8.6, 6.3), (0, 8), (0, 12), [0, 2, 4, 6, 8], [0, 3, 6, 9, 12], "speed $u_0$ in mm/s", "pressure below in kPa")
    c.path([g(8 * k / 160, lift(8 * k / 160 / 1000)[0]) for k in range(161)], color=ROSE, width=2.2)
    c.segment(g(0, WEIGHT), g(8, WEIGHT), color=SAND, width=0.9, dash="dashed")
    m = next(k / 1000 for k in range(1, 8000) if lift(k / 1e6)[1] > 1)
    assert round(m, 1) == 3.3 and round(WEIGHT, 1) == 9.4
    dot(c, *g(m, WEIGHT), 0.12)
    c.segment(g(m, 0), g(m, WEIGHT), color=GREY, width=0.7, dash="dashed")
    words(c, *g(0.2, 10.3), "the weight of the bed", pos="right", colour=SAND)
    words(c, *g(3.5, 1.0), "3.3: it begins to float", pos="right")
    words(c, *g(1.9, 3.3), ["it", "lies"], pos="right")
    words(c, *g(5.3, 7.0), "it floats")
    h = lift(6e-3)[1]
    vessel(c, 10.2, 1.0, 1, "2 mm/s", 0.45)
    vessel(c, 12.3, h, 2, "6 mm/s", 0.75)
    says(c, 8.6, 0.12, "computed")


@figure("t2-06-bed-like-a-liquid", size=(FULL, 2.8), kind="apparatus",
        alt="Three vessels with floating sand. In the first a light ball swims on the sand and a heavy one lies at the bottom. The second is tilted, and the surface "
            "of the sand is level. In the third the sand runs in a jet out of a hole in the side.")
def liquid(c):
    page(c, FULL, 2.8)
    rng = random.Random(6)
    top, w = 4.6, 1.25
    def dots(poly, n):
        k = 0
        while k < n:
            x, y = rng.uniform(min(p[0] for p in poly), max(p[0] for p in poly)), rng.uniform(min(p[1] for p in poly), max(p[1] for p in poly))
            inside = False
            for (ax, ay), (bx, by) in zip(poly, poly[1:] + poly[:1]):
                if (ay > y) != (by > y) and x < (bx - ax) * (y - ay) / (by - ay) + ax:
                    inside = not inside
            if inside:
                c.circle((x, y), 0.035, n=10, fill=SAND, color=None, width=0)
                k += 1
    for x, name in ((2.3, "it carries a ball"), (6.75, "it stays level"), (11.0, "it runs out")):
        words(c, x, 0.4, name)
        turn = -0.28 if x == 6.75 else 0.0
        at = lambda a, b, x=x, t=turn: (x + a * math.cos(t) - (b - 3.6) * math.sin(t), 3.6 + a * math.sin(t) + (b - 3.6) * math.cos(t))    # noqa: E731
        lift_ = 0.15 if turn else 0
        q = lambda a, b: (at(a, b)[0], at(a, b)[1] + lift_)            # noqa: E731
        a, b, d, e = q(-w, 6.3), q(-w, 1.6), q(w, 1.6), q(w, 6.3)
        cut = lambda p, r, y: (p[0] + (r[0] - p[0]) * (y - p[1]) / (r[1] - p[1]), y)    # noqa: E731
        poly = [cut(b, a, top), b, d, cut(d, e, top)]
        c.path(poly, closed=True, color=None, fill=tint(SAND, 0.80), layer=BACK)
        dots(poly, 260)
        c.segment(poly[0], poly[3], color=SAND, width=1.0)
        c.path([a, b, d, e], color="ink", width=1.5)
        for s in (-0.8, 0, 0.8):
            p = q(s, 1.55)
            c.arrow((q(s, 0.9)[0], q(s, 0.9)[1]), p, color=BLUE, width=1.3)
    c.circle((1.75, top + 0.12), 0.42, fill="white", color="ink", width=1.3, layer=4)
    words(c, 1.75, top + 0.85, "light")
    c.circle((2.85, 2.0), 0.36, fill=tint(GREY, 0.2), color="ink", width=1.3, layer=4)
    hole = (11.0 + w, 2.9)
    c.segment((hole[0], 2.8), (hole[0], 3.05), color="white", width=3)
    jet = [(hole[0] + 0.85 * t, 2.93 - 1.9 * t * t) for t in [k / 20 for k in range(21)]]
    c.path(jet, color=SAND, width=3.2)
    c.path(jet, color=tint(SAND, 0.5), width=1.8, dash="dashed")
    words(c, 4.35, 1.35, ["air from", "below"], colour=BLUE)


@figure("t2-06-history-first-fluid-bed", size=(FULL, 3.4), kind="apparatus",
        alt="Two vessels with floating beds, joined by two pipes so that grains run round. Oil vapour goes into the left bed, and smaller molecules leave at its "
            "top. Air goes into the right bed, and burnt gas leaves at its top.")
def history(c):
    page(c, FULL, 3.4)
    rng = random.Random(2)
    for x, top, name, col in ((3.9, 5.0, ["here oil", "is cut"], AMBER), (9.6, 5.0, ["here soot", "is burnt"], HEAT)):
        c.path([(x - 1.2, 6.6), (x - 1.2, 2.3), (x - 0.4, 1.7), (x + 0.4, 1.7), (x + 1.2, 2.3), (x + 1.2, 6.6), (x + 0.4, 7.2), (x - 0.4, 7.2)], closed=True, color="ink", width=1.6,
               fill=tint(col, 0.93), layer=BACK)
        c.path([(x - 1.2, top), (x - 1.2, 2.3), (x - 0.4, 1.7), (x + 0.4, 1.7), (x + 1.2, 2.3), (x + 1.2, top)], closed=True, color=None, fill=tint(col, 0.78), layer=BACK)
        for _ in range(150):
            a, b = rng.uniform(-1.1, 1.1), rng.uniform(2.35, top)
            if abs(b - 3.8) < 0.45 and abs(a) < 0.95:
                continue
            c.circle((x + a, b), 0.045, n=10, fill="ink" if (x < 5 and rng.random() < 0.6) or (x > 5 and rng.random() < 0.15) else SAND, color=None, width=0)
        words(c, x, 3.8, name)
    c.path([(3.9, 0.7), (3.9, 1.65)], color=AMBER, width=2.4, arrow="->")
    words(c, 3.65, 0.9, "oil vapour", pos="left", colour=AMBER)
    c.path([(9.6, 0.7), (9.6, 1.65)], color=BLUE, width=2.4, arrow="->")
    words(c, 9.85, 0.9, "air", pos="right", colour=BLUE)
    c.path([(3.9, 7.25), (3.9, 8.2)], color=GREEN, width=2.4, arrow="->")
    words(c, 3.65, 7.9, ["smaller", "molecules"], pos="left", colour=GREEN)
    c.path([(9.6, 7.25), (9.6, 8.2)], color=GREY, width=2.4, arrow="->")
    words(c, 9.85, 7.9, "burnt gas", pos="right", colour=GREY)
    c.path([(5.15, 2.7), (6.1, 2.7), (7.4, 4.4), (8.35, 4.4)], color="ink", width=2.2, arrow="->")
    c.path([(8.35, 2.7), (7.4, 2.7), (6.1, 4.4), (5.15, 4.4)], color="white", width=5)
    c.path([(8.35, 2.7), (7.4, 2.7), (6.1, 4.4), (5.15, 4.4)], color=SAND, width=2.2, arrow="->")
    words(c, 6.75, 5.2, "grains run round")
    words(c, 6.0, 2.25, "with soot", pos="center")
    words(c, 7.75, 2.25, "clean", colour=SAND)
    flux(c, (11.0, 3.6), (12.4, 3.6), "heat", width=1.5)
    words(c, 11.8, 4.2, "heat", colour=HEAT)

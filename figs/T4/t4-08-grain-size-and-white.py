"""T4, Chapter 8: the light that a mass of pigment turns back against the size of its grains, the still picture of grain-size-and-white"""

from _t4_08 import dot, graph, GREY, INDEX, math, page, SALT_INK, says, TITAN_INK, words

from chb.figlib import FULL, figure

H = 2.8


@figure("t4-08-grain-size-and-white", size=(FULL, H), aspect="auto", kind="graph",
        alt="Size of the grains from 0 to 1 micrometre to the right; upwards how strongly a given volume of grains turns light back, from 0 to 10. The curve of rutile climbs steeply from almost nothing to a peak of 9.8 near 0.21 micrometres and falls slowly. The curve of zinc oxide is low, with its peak of 2.1 at 0.28. Three marks on the curve of rutile: 1 too fine, a clear film; 2 the best size; 3 too coarse, too few grains.")
def f(c):
    page(c, FULL, H)
    def one_wave(n, size, light, around=INDEX["binder"]):
        """Light that is turned back by one volume of round grains, per micrometre: 1.5 Q (1 - g) / size, from the series of Mie."""
        x, m = math.pi * size * around / light, n / around
        last, y = int(x + 4 * x ** (1 / 3) + 2) + 1, m * x
        top = int(max(last, y) + 16)
        d = [0.0] * (top + 1)
        for k in range(top, 0, -1):
            d[k - 1] = k / y - 1 / (d[k] + k / y)
        p0, p1, c0, c1, waves = math.cos(x), math.sin(x), -math.sin(x), math.cos(x), []
        for k in range(1, last + 1):
            p, q = (2 * k - 1) * p1 / x - p0, (2 * k - 1) * c1 / x - c0
            now, old = complex(p, -q), complex(p1, -c1)
            waves.append(tuple((f * p - p1) / (f * now - old) for f in (d[k] / m + k / x, d[k] * m + k / x)))
            p0, p1, c0, c1 = p1, p, c1, q
        full = 2 / x ** 2 * sum((2 * k + 1) * (abs(a) ** 2 + abs(b) ** 2) for k, (a, b) in enumerate(waves, 1))
        ahead = sum((2 * k + 1) / (k * (k + 1)) * (a * b.conjugate()).real for k, (a, b) in enumerate(waves, 1))
        ahead += sum(k * (k + 2) / (k + 1) * (a * e.conjugate() + b * g.conjugate()).real for k, ((a, b), (e, g)) in enumerate(zip(waves, waves[1:]), 1))
        return 1.5 * (full - 4 / x ** 2 * ahead) / size


    def turned(n, size):
        """The mean over green light, from 0.50 to 0.60 micrometres."""
        return sum(one_wave(n, size, 0.5 + 0.01 * k) for k in range(11)) / 11


    assert round(one_wave(2.609, 0.2, 0.55), 1) == 9.7 and round(one_wave(2.609, 1.0, 0.55), 1) == 1.2
    f = graph(c, (0, 1), (0, 10.8), (1.4, 1.55, 9.9, 5.9), (0, 0.2, 0.4, 0.6, 0.8, 1), (0, 2, 4, 6, 8, 10), "size of the grains, micrometres", "light turned back by the same mass", down=0.75)
    for name, n, ink, peak in (("rutile", INDEX["rutile"], TITAN_INK, 0.21), ("zinc oxide", INDEX["zinc oxide"], SALT_INK, 0.28)):
        line = [(k / 200, turned(n, k / 200)) for k in range(3, 201)]
        best = max(line, key=lambda q: q[1])
        assert abs(best[0] - peak) < 0.008, best
        c.path([f(0, 0)] + [f(*q) for q in line], color=ink, width=1.9)
        c.segment(f(best[0], 0), f(*best), color=ink, width=0.9, dash="dashed")
        words(c, f(0.4 if n > 2.5 else 0.45, 0)[0], f(0, 7.6 if n > 2.5 else 2.5)[1], name, pos="right", colour=ink)
        if n > 2.5:
            marks = [(0.045, turned(n, 0.045)), best, (0.9, turned(n, 0.9))]
    for k, (size, high), lines in zip((1, 2, 3), marks, (["too fine:", "a clear film"], ["the best size,", "about 0.21"], ["too coarse:", "too few grains"])):
        y = 6.0 - 1.35 * (k - 1)
        for p in (f(size, high), (10.7, y)):
            c.circle(p, 0.24, fill="#ffffff", color=TITAN_INK, width=1.2)
            words(c, *p, str(k), colour=TITAN_INK)
        words(c, 11.05, y, lines, pos="right")
    says(c, 13.3, 0.35, "model: single round grains in a binder, green light")

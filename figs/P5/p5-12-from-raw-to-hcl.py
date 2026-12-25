"""P5, Chapter 12, fig:ftr-to-hcl. Four steps from the raw signal to the band."""

from _p5_10 import FULL, GREY, INK, SHAKE, Graph, W, figure, page, rect, say, says
from _p5_12 import ALL, GRID, absorbance, cut, light, np, pairs, signal, spectrum, way

H = 3.6
GAS, EMPTY = signal(light(True)), signal(light(False))
NU, A = absorbance(ALL, zeros=2, with_gas=GAS, empty=EMPTY)
_, ONE = spectrum(GAS, ALL, zeros=2)
_, NONE = spectrum(EMPTY, ALL, zeros=2)
MOST = NONE.max()


def thin(points, n=16):
    """Of each n points only the lowest and the highest one."""
    out = []
    for i in range(0, len(points), n):
        part = points[i:i + n]
        lo, hi = min(part, key=lambda p: p[1]), max(part, key=lambda p: p[1])
        out += [lo, hi] if lo[0] < hi[0] else [hi, lo]
    return out


@figure("p5-12-from-raw-to-hcl", size=(FULL, H), kind="graph",
        alt="Four pictures. First the raw signal with its spike. Second the light at each wavenumber, a broad hill with thin cuts near 2900, and behind it the smooth hill without gas. Third the ratio, flat at 1 with cuts down to a third. Fourth the absorbance, a comb of lines with a gap in the middle. Two enlarged pieces show the line at 2925.9 with its lower twin at 2923.7, as cuts and as peaks.")
def draw(c):
    page(c, FULL, H)
    a = Graph(c, (0.45, 5.6, 5.9, 8.3), (-0.01, 0.15), (-0.55, 1.05))
    k = np.arange(-150, 2370)
    a.line(pairs(np.sign(k) * way(abs(k)), GAS[abs(k)]), INK, 0.9)
    a.frame((), [(0, "0"), (0.05, "0.5"), (0.1, "1")], grid=False)
    b = Graph(c, (7.3, 5.6, W - 0.25, 8.3), (500, 4500), (0, 1.08))
    b.line(cut(GRID, light(False), 500, 4500)[::200], GREY, 0.8)
    b.line(thin(pairs(*(np.array(v) for v in zip(*cut(NU, ONE / MOST, 500, 4500), strict=True)))), SHAKE, 0.8)
    b.frame((), (1000, 2000, 3000, 4000), grid=False)
    low, high = 2700, 3080
    d = Graph(c, (0.45, 1.1, 5.9, 4.2), (low, high), (0, 1.08))
    d.line(thin(cut(NU, 10 ** -A, low, high), 6), SHAKE, 0.8)
    e = Graph(c, (7.3, 1.1, W - 0.25, 4.2), (low, high), (0, 0.66))
    e.line(thin(cut(NU, A, low, high), 6), SHAKE, 0.8)
    for g in (d, e):
        g.frame((), (2700, 2800, 2900, 3000), grid=False)
    for g, x0, wide, y0, y1, rng, f in ((d, 4.62, 1.2, 1.2, 2.2, (0.3, 1.02), 10 ** -A), (e, 7.55, 1.35, 2.95, 4.15, (0, 0.46), A)):
        z = Graph(c, (x0, y0, x0 + wide, y1), (2922.5, 2927.2), rng)
        rect(c, x0 - 0.06, y0 - 0.06, x0 + wide + 0.06, y1 + 0.06, GREY, "white", 0.6)
        z.line(cut(NU, f, 2922.5, 2927.2), SHAKE, 1.2)
    say(c, 0.45, 8.75, "1. the signal, against the way in mm", pos="right")
    say(c, 7.3, 8.75, "2. the light, with and without gas", pos="right")
    say(c, 0.45, 4.6, "3. the ratio", pos="right")
    say(c, 7.3, 4.6, "4. the absorbance", pos="right")
    say(c, W / 2, 0.25, "2, 3 and 4 against the wavenumber, cm⁻¹", color=GREY)
    says(c, W - 0.25, 0.25, "calculated")

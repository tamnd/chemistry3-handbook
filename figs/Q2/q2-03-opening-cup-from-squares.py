"""Q2, Chapter 3, fig:bas-opening. One cup from 7, 24, 58 and 115 squares, with the results for water in sets of the same size. Data: data/Q2/water-ladder."""
from _q2_03 import FULL, INK, SET, STRUT, figure, ladder, lines, np, num, page, tint

N = 192
LETTERS = {"T": ("11111", "00100", "00100", "00100", "00100", "00100", "00100"), "E": ("11111", "10000", "10000", "11110", "10000", "10000", "11111"),
           "A": ("01110", "10001", "10001", "11111", "10001", "10001", "10001")}


def cup():
    """The picture: how dark each of N times N places is, with a word on the cup."""
    y, x = np.mgrid[0:N, 0:N] / N
    p = np.full((N, N), 0.05)
    p[y < 0.19] = 0.3                                                        # the table
    ring = ((x - 0.70) / 0.17) ** 2 + ((y - 0.52) / 0.19) ** 2
    p[(ring < 1) & (ring > 0.42)] = 0.75
    half = 0.27 - 0.05 * np.clip((0.3 - y) / 0.17, 0, 1) ** 2
    p[(np.abs(x - 0.42) < half) & (y > 0.13) & (y < 0.8)] = 0.75
    p[((x - 0.42) / 0.27) ** 2 + ((y - 0.8) / 0.06) ** 2 < 1] = 0.45
    for k, letter in enumerate("TEA"):
        for i, row in enumerate(LETTERS[letter]):
            for j, dot in enumerate(row):
                if dot == "1":
                    a, b = int(N * (0.27 + 0.105 * k + 0.0155 * j)), int(N * (0.55 - 0.0155 * i))
                    p[b:b + 3, a:a + 3] = 0.5
    return p


def cut(p, n, start):
    """n squares: again and again the square with the largest rest is cut into four."""
    s = N // start
    parts = [(i * s, j * s, s) for i in range(start) for j in range(start)]

    def rest(q):
        a, b, w = q
        return p[b:b + w, a:a + w].var() * w * w

    while len(parts) < n:
        q = max(parts, key=rest)
        parts.remove(q)
        a, b, w = q
        h = w // 2
        parts += [(a, b, h), (a + h, b, h), (a, b + h, h), (a + h, b + h, h)]
    assert len(parts) == n
    return parts


@figure("q2-03-opening-cup-from-squares", size=(FULL, 1.8), kind="story",
        alt="The same cup four times, made from 7, 24, 58 and 115 squares in shades of grey. With 7 squares there is only a dark patch, with 58 a cup with a handle. A word on it cannot be read in any of them. "
            "Under them stand the energies of water, from minus 74.96303 to minus 76.06479 hartree, and the dipole moments 1.73, 2.06, 2.03 and 2.01 debye.")
def opening(c):
    page(c, FULL, 1.8)
    p, l = cup(), ladder()
    side, y0 = 2.95, 1.5
    for k, (n, start, s) in enumerate(((7, 1, "sto-3g"), (24, 3, "cc-pvdz"), (58, 1, "cc-pvtz"), (115, 1, "cc-pvqz"))):
        assert l[s][0] == n
        x0 = 0.12 + 3.42 * k
        for a, b, w in cut(p, n, start):
            u, v, h = x0 + side * a / N, y0 + side * b / N, side * w / N
            c.polygon([(u, v), (u + h, v), (u + h, v + h), (u, v + h)], color="light", width=0.3, fill=tint(INK, 1 - p[b:b + w, a:a + w].mean()))
        lines(c, x0 + side / 2, 1.1, f"{n} functions, {SET[s]}", STRUT + num(l[s][1], 5) + r" $E_\mathrm{h}$", f"{l[s][2]:.2f} D", step=0.5)

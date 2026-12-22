"""Shared by the figures of F1, Chapter 9: the colours, the glucose of hudson1917, the numbers of CO2, and a small matrix.

Each number that the text gives is checked here, or in the program of its figure, with an `assert`.
"""

import math

import numpy as np

from chb.figlib import elements

# The colours of the chapter. All have 4:1 or more on white.
FIRST = "#2F6690"        # the first unit arrow and the first column; blue
SECOND = "#B3471B"       # the second unit arrow and the second column; red-brown
KEEP = "#0F6868"         # a direction that stays; green
OTHER = "#5B3E8C"        # the second direction that stays; violet

# ------------------------------------------------------------------- glucose in water at 25 °C (hudson1917, hudson1917a)
BETA = (113.4 - 52.2) / (113.4 - 19)                   # the share of the beta form at rest, from the rotations
SUM_K = 0.01050 * math.log(10)                         # 1/min, both ways together; the table has common logarithms
KF, KR = SUM_K * BETA, SUM_K * (1 - BETA)              # 1/min, alpha to beta and back


def exact(t):
    """The matrix of t minutes: the columns are what becomes of pure alpha and of pure beta."""
    gone = 1 - math.exp(-SUM_K * t)
    return np.array([[1 - BETA * gone, (1 - BETA) * gone], [BETA * gone, 1 - (1 - BETA) * gone]])


M = np.array([[0.80, 0.11], [0.20, 0.89]])             # a quarter of an hour, with two digits: the matrix of the text
assert np.array_equal(np.round(exact(15), 2), M)
assert (round(BETA, 2), round(KF, 4), round(KR, 4), round(SUM_K, 3)) == (0.65, 0.0157, 0.0085, 0.024)
assert np.allclose(M @ (100, 0), (80, 20)) and np.allclose(M @ (80, 20), (66.2, 33.8)) and np.allclose(M @ (100, 50), (85.5, 64.5))
assert np.allclose(M @ M, [[0.662, 0.1859], [0.338, 0.8141]])
TAKE = np.array([[1, 0], [0, 0.5]])                    # an enzyme takes half of the beta form
assert np.allclose(TAKE @ M @ (100, 0), (80, 10)) and np.allclose(M @ TAKE @ (100, 0), (80, 20))
assert np.allclose(TAKE @ M, [[0.80, 0.11], [0.10, 0.445]]) and np.allclose(M @ TAKE, [[0.80, 0.055], [0.20, 0.445]])

# ------------------------------------------------------------------- carbon dioxide (nistwebbookco2)
SYM, ANTI, BEND = 1333, 2349, 667                      # 1/cm
assert 2 * SYM == 2666 and round(ANTI / SYM, 3) == 1.762


# ------------------------------------------------------------------- drawing
def num(v, digits=2):
    """A number with a real minus sign and no zeros at the end."""
    s = f"{v:.{digits}f}"
    if "." in s and digits > 2:
        s = s.rstrip("0").rstrip(".")
    return s.replace("-", "−")


def matrix(c, at, rows, colours=(FIRST, SECOND), dx=1.0, dy=0.7, shade=(), row=None, size="", ink=None):
    """A matrix with its centre at `at`: strings in rows, one colour for each column, in round brackets.

    shade is a set of columns that get a tint, and row is a row that gets a frame. Gives back its half width.
    """
    n, k = len(rows), len(rows[0])
    w, h = k * dx / 2, n * dy / 2
    x0, y0 = at[0] - w, at[1] + h
    for j in shade:
        c.region([(x0 + j * dx + 0.06, y0), (x0 + (j + 1) * dx - 0.06, y0), (x0 + (j + 1) * dx - 0.06, y0 - 2 * h),
                  (x0 + j * dx + 0.06, y0 - 2 * h)], color=colours[j], k=0.86)
    if row is not None:
        c.rounded_rect(x0 + 0.03, y0 - (row + 1) * dy + 0.04, x0 + 2 * w - 0.03, y0 - row * dy - 0.04, 0.1, color="ink", width=0.9)
    for i, r in enumerate(rows):
        for j, words in enumerate(r):
            c.text((x0 + (j + 0.5) * dx, y0 - (i + 0.5) * dy), words, pos="center", gap=0, color=ink or colours[j % len(colours)],
                   size=size)
    for s, x in ((-1, x0), (1, x0 + 2 * w)):
        c.path([(x + s * (0.04 + 0.13 * (1 - (2 * t - 1) ** 2)), y0 + 0.08 - (2 * h + 0.16) * t) for t in np.linspace(0, 1, 21)],
               color="ink", width=0.9)
    return w


def hundred(c, at, alpha, side=2.0):
    """A square of 100 grains, `alpha` of them alpha (blue, full) and the others beta (red-brown, open)."""
    s = side / 10
    for i in range(100):
        p = (at[0] + (i % 10 + 0.5) * s, at[1] + side - (i // 10 + 0.5) * s)
        if i < alpha:
            c.circle(p, 0.36 * s, fill=FIRST, color=FIRST, width=0.5)
        else:
            c.circle(p, 0.34 * s, fill="white", color=SECOND, width=1.0)


def co2(c, x, y, moves, gap=1.5, scale=1.0, arrows=True):
    """Three balls and two springs, O C O, moved by `moves`, with an arrow above each ball that moves."""
    from chb.figlib import physics as ph
    px = [x - gap + moves[0], x + moves[1], x + gap + moves[2]]
    for a, b in ((0, 1), (1, 2)):
        ph.spring(c, (px[a] + 0.3 * scale, y), (px[b] - 0.3 * scale, y), coils=6, width=0.2 * scale, lead=0.05)
    for p, s in zip(px, "OCO", strict=True):
        elements.atom(c, (p, y), s, 0.3 * scale, "symbol")
    return px

# ------------------------------------------------------------------- the directions that the glucose matrix keeps
REST = np.array([11.0, 20.0]) / 31                     # the shares at rest from the rounded matrix
SWAP = np.array([1.0, -1.0])
assert np.allclose(M @ (11, 20), (11, 20)) and np.allclose(M @ SWAP, 0.69 * SWAP) and np.allclose(M @ (10, -10), (6.9, -6.9))
assert np.array_equal(np.round(100 * REST, 1), (35.5, 64.5)) and round(100 * (1 - BETA), 1) == 35.2
assert np.allclose(np.roots([1, -1.69, 0.69]), (1, 0.69)) and round(float(np.linalg.det(M)), 9) == 0.69


def walk(start, n):
    """The mixture after 0, 1, ..., n quarters of an hour."""
    out = [np.array(start, float)]
    for _ in range(n):
        out.append(M @ out[-1])
    return out


assert [tuple(np.round(p, 1)) for p in walk((100, 0), 4)[1:]] == [(80, 20), (66.2, 33.8), (56.7, 43.3), (50.1, 49.9)]
assert [tuple(np.round(p, 1)) for p in walk((0, 100), 2)[1:]] == [(11, 89), (18.6, 81.4)]
assert all(np.allclose(p, 100 * REST + 100 * REST[1] * 0.69**k * SWAP) for k, p in enumerate(walk((100, 0), 16)))
assert round(100 * REST[1] * 0.69**16, 2) == 0.17 and round(100 * REST[1] * 0.69**4, 1) == 14.6
assert round(15 * math.log(2) / -math.log(0.69)) == 28 and round(math.log(2) / SUM_K) == 29

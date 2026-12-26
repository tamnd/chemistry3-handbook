"""P6, Chapter 9, fig:lef-triangles. A net of triangles with six lines at each point, three arrows in and three out."""

from _p6_09 import FULL, WAY, page, random
from chb.figlib import figure

ROWS, COLS = 3, 6
STEPS = ((0, 1), (1, 0), (1, -1))               # to the right, up to the right, up to the left


def arrows(seed):
    """For each line, named by its lower or left point and its direction, True when the arrow runs along the direction. The edges are
    joined while the walk sets the arrows, so each point gets three in and three out."""
    rnd, lot = random.Random(seed), {(r, k, m): None for r in range(ROWS) for k in range(COLS) for m in range(3)}

    def free(r, k):
        go = [((r, k, m), True, ((r + a) % ROWS, (k + b) % COLS)) for m, (a, b) in enumerate(STEPS)]
        go += [(((r - a) % ROWS, (k - b) % COLS, m), False, ((r - a) % ROWS, (k - b) % COLS)) for m, (a, b) in enumerate(STEPS)]
        return [t for t in go if lot[t[0]] is None]
    while None in lot.values():
        p = rnd.choice([t[:2] for t, v in lot.items() if v is None])
        while free(*p):
            line, along, q = rnd.choice(free(*p))
            lot[line], p = along, q
    for r in range(ROWS):
        for k in range(COLS):
            n = sum(lot[r, k, m] for m in range(3)) + sum(not lot[(r - a) % ROWS, (k - b) % COLS, m] for m, (a, b) in enumerate(STEPS))
            assert n == 3
    return lot


@figure("p6-09-problem-net-of-triangles", size=(FULL, 2.3), kind="drawing",
        alt="Three rows of six points in a net of triangles. Each point has six lines with one arrow on each: three arrows go out and three "
            "come in.")
def f(c):
    page(c, FULL, 2.3)
    lot, a, x0, y0, g = arrows(6), 1.72, 1.55, 1.42, 0.13

    def at(r, k):
        return x0 + a * (k + r / 2), y0 + a * 0.866 * r
    for r in range(ROWS):
        for k in range(COLS):
            x, y = at(r, k)
            for m, (dr, dk) in enumerate(STEPS):
                u, v = dk + dr / 2, 0.866 * dr
                inside = r + dr < ROWS and 0 <= k + dk < COLS
                ends = [(x, y, a if inside else 0.6 * a, lot[r, k, m])]
                pr, pk = (r - dr) % ROWS, (k - dk) % COLS
                if not (0 <= r - dr and 0 <= k - dk < COLS):
                    u2 = 0.6 * a
                    p, q = (x - g * u, y - g * v), (x - u2 * u, y - u2 * v)
                    c.segment(*((q, p) if lot[pr, pk, m] else (p, q)), color=WAY, width=1.2, arrow="->")
                for px, py, e, along in ends:
                    p, q = (px + g * u, py + g * v), (px + (e - g * inside) * u, py + (e - g * inside) * v)
                    c.segment(*((p, q) if along else (q, p)), color=WAY, width=1.2, arrow="->")
            c.circle((x, y), 0.08, fill="ink", width=0.4)

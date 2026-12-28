"""E3, Chapter 4, fig:egg-curd. The same balls three times: alone, in a wide net, in a smaller net with liquid around it."""

from _e3_04 import BACK, FULL, GREY, PALE, figure, heads, lattice, math, page, random, way, words

R = 0.125


def fit(places, x, y):
    """Moves the places so that the middle of their box lies at (x, y)."""
    a = [(min(p[k] for p in places) + max(p[k] for p in places)) / 2 for k in (0, 1)]
    return [(p[0] - a[0] + x, p[1] - a[1] + y) for p in places]


@figure("e3-04-curd-shrinks", size=(FULL, 2.5), aspect="auto", kind="particles",
        alt="Three equal boxes of liquid with the same number of small balls. First the balls are spread out, each alone. Then they are "
            "joined to a net with wide gaps that fills the box. Then the net is smaller, its gaps are narrow, each ball touches "
            "more others, and clear liquid stands around it.")
def curd(c):
    page(c, FULL, 2.5)
    wide = lattice(15, 21, lambda i, j: j % 5 == 0 or (i + (2 if (j // 5) % 2 else 0)) % 5 == 0, R)
    rng = random.Random(2)
    alone = []
    while len(alone) < len(wide):
        p = (rng.uniform(0, 3.75), rng.uniform(0, 4.6))
        if all(math.dist(p, q) > 0.305 for q in alone):
            alone.append(p)
    small = [(i, j) for j in range(14) for i in range(11) if not (i % 4 == 1 + 2 * ((j // 3) % 2) and j % 3 == 1)]
    full = [p for p in small if p[1] < len(wide) // 10]                    # rows without a rest, and the rest goes into holes
    full = [p for p in full if p[1] < max(j for _, j in small[:len(wide)])]
    holes = [(i, j) for j in range(14) for i in range(11) if (i, j) not in small and j < 9]
    small = set(full + holes[::2][:len(wide) - len(full)])
    tight = lattice(11, 14, lambda i, j: (i, j) in small, R)
    assert len(alone) == len(wide) == len(tight)
    for k, (places, name) in enumerate(((alone, "each by itself"), (wide, "joined to a wide net"), (tight, "some hours later"))):
        x = 0.15 + 4.6 * k
        c.polygon([(x, 0.2), (x + 4.05, 0.2), (x + 4.05, 5.3), (x, 5.3)], color=GREY, fill=PALE, width=1.3, layer=BACK)
        heads(c, fit(places, x + 2.02, 2.75), R)
        words(c, x + 2.02, 5.8, name)
        if k:
            way(c, (x - 0.5, 2.75), (x - 0.05, 2.75))

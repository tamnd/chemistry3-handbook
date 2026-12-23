"""P4, Chapter 4, fig:ste-counters-example. One game with invented luck, and the mean of all games, computed from the chances."""

import random

from _p4_04 import FORMED, FULL, GREY, HIDDEN, USED, page, pl

from chb.figlib import figure

TURNS = range(41)


def game(seed):
    """One game: the A, the pairs and the products after each turn."""
    rnd, a, b, pairs, products = random.Random(seed), [1] * 20, [1] * 20, 0, 0
    out = [(20, 0, 0)]
    for _ in range(40):
        i, j = rnd.randrange(20), rnd.randrange(20)
        if a[i] and b[j]:
            a[i] = b[j] = 0
            pairs += 1
        heads = sum(rnd.random() < 0.5 for _ in range(pairs))
        pairs, products = pairs - heads, products + heads
        out.append((sum(a), pairs, products))
    return out


def mean():
    """The mean of all games: the chance of each number of A follows from the chance (a/20)^2 of a meeting."""
    chance, pairs, out = [0.0] * 20 + [1.0], 0.0, [(20.0, 0.0, 0.0)]
    for _ in range(40):
        meet = sum(p * (a / 20) ** 2 for a, p in enumerate(chance))
        chance = [p * (1 - (a / 20) ** 2) + (chance[a + 1] * ((a + 1) / 20) ** 2 if a < 20 else 0) for a, p in enumerate(chance)]
        pairs = (pairs + meet) / 2
        left = sum(a * p for a, p in enumerate(chance))
        out.append((left, pairs, 20 - left - pairs))
    return out


ONE, MEAN = game(1), mean()
assert [round(MEAN[t][0], 1) for t in (10, 20, 30, 40)] == [13.1, 9.8, 7.8, 6.5]
assert round(MEAN[10][2], 1) == 6.4 and round(MEAN[40][2] - MEAN[30][2], 1) == 1.4
assert all(a + p + q == 20 for a, p, q in ONE)


@figure("p4-04-lab-counts-example", size=(FULL, 2.4), kind="graph",
        alt="Left, one game in steps: the A fall from 20, the products rise, and there are never more than a few pairs. Right, the mean of all games: the A fall to 6.5 after 40 turns, the products rise to 13.4, the pairs stay under 1. A dashed line, the law of two "
            "partners, lies close to the A.")
def two_games(c):
    page(c, FULL, 2.4)
    for x, data, open_ in ((1.0, ONE, True), (7.8, MEAN, False)):
        f = pl.Frame(c, (0, 40), (0, 21), box=(x, 0.9, x + 4.75, 5.1))
        f.axes(r"\mathrm{turn}", r"\mathrm{number}", "", "", xticks=(0, 10, 20, 30, 40), yticks=(0, 5, 10, 15, 20), over=0.2)
        if not open_:
            f.curve(lambda t: 1 / (1 / 20 + t / 400), 0, 40, color=GREY, dash="dashed", width=1.6)
        for k, color in enumerate((USED, HIDDEN, FORMED)):
            if open_:
                for t in TURNS:
                    c.point(f(t, data[t][k]), color=color, hollow=True, r=1.1)
            else:
                f.curve((list(TURNS), [v[k] for v in data]), color=color)
        c.text(f(33, 9.3 if not open_ else data[33][0]), "A", pos="above", gap=3, color=USED)
        c.text(f(33, data[33][2]), "products", pos="above", gap=3, color=FORMED)
        c.text(f(24, 0.9), "pairs", pos="above", gap=5, color=HIDDEN)
        c.text((x + 2.6, 5.75), "one game, invented luck" if open_ else "the mean of all games", pos="center", color="muted")

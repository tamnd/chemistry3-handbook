"""M1, Chapter 5, fig:flr-two-narrow-ones-become-one. Chains of 30 and 90 units that exchange pieces by chance."""

import random

from _m1_05 import GREY, ONE, THREE, TWO, graph, page, share, words

from chb.figlib import FULL, figure

CHAINS, WIDE = 60000, 6


def exchange(chains, moves, dice):
    """One chain is hit at one of its links by the end of another chain and gives it the piece behind the cut."""
    n, top = len(chains), 800
    for _ in range(moves):
        while True:
            i = dice.randrange(n)
            if dice.random() * top < chains[i] - 1:
                break
        j = dice.randrange(n)
        if i != j:
            cut = dice.randrange(1, chains[i])
            chains[j] += chains[i] - cut
            chains[i] = cut


def hills(chains):
    """The share of the mass in percent for each unit of length, in strips."""
    total, box = sum(chains), [0] * 60
    for n in chains:
        if (n - 1) // WIDE < 60:
            box[(n - 1) // WIDE] += n
    return [(WIDE * k + (WIDE + 1) / 2, 100 * m / total / WIDE) for k, m in enumerate(box)]


@figure("m1-05-two-narrow-ones-become-one", size=(FULL, 3.0), kind="graph",
        alt="The share of the mass in percent against the length from 0 to 300 units. At the start two narrow hills stand at 30 and at 90 units. After one exchange for every two chains they are low, and mass has gone between and beside them. After eight exchanges for each chain the dots lie on the curve of the law with its top at 60 units.")
def two(c):
    page(c, FULL, 3.0)
    f = graph(c, (0, 300), (0, 4), (1.2, 1.25, 12.6, 6.7), range(0, 301, 30), range(5), "length, units", "share of the mass, percent")
    dice = random.Random(8)
    chains = [max(1, round(dice.gauss(30 if k % 2 else 90, 6))) for k in range(CHAINS)]
    mean = sum(chains) / CHAINS
    assert abs(mean - 60) < 0.1
    c.path([f(x, y) for x, y in hills(chains) if x < 300], color=GREY, width=1.5)
    exchange(chains, CHAINS // 2, dice)
    c.path([f(x, y) for x, y in hills(chains) if x < 300], color=TWO, width=1.6, dash="dashed")
    exchange(chains, 15 * CHAINS // 2, dice)
    assert abs(sum(chains) / CHAINS - mean) < 1e-9
    assert abs(sum(n * n for n in chains) / sum(chains) - 119) < 3
    p = 1 - 1 / 60
    f.curve(lambda x: 100 * share(p, x), 1, 300, color=ONE, width=1.8, n=300)
    for x, y in hills(chains):
        if x < 300:
            c.circle(f(x, y), 0.06, fill=THREE, color=None)
    words(c, *f(103, 2.5), "start: 30 and 90 units", pos="right", colour=GREY)
    words(c, *f(103, 2.05), "one exchange for two chains", pos="right", colour=TWO)
    words(c, *f(103, 1.6), "dots: eight for each chain; line: the law", pos="right", colour=ONE)

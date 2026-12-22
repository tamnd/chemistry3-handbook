"""Shared by the figures of F1, Section 7.7: the chain of 64 paper slips, one simulated game and the band of 20,000 games."""

import random

N = 64


def game(rng, one=0.5, two=0.5, rounds=8):
    """The place of each slip (0, 1 or 2) after each round. The slips of B are thrown before those of A."""
    place = [0] * N
    out = [tuple(place)]
    for _ in range(rounds):
        for i, p in enumerate(place):
            if p < 2 and rng.random() < (one, two)[p]:
                place[i] = p + 1
        out.append(tuple(place))
    return out


def in_b(run):
    return [r.count(1) for r in run]


def expected(one, two, rounds=8):
    a, b, out = float(N), 0.0, []
    for _ in range(rounds + 1):
        out.append(b)
        a, b = a * (1 - one), b * (1 - two) + a * one
    return out


def band(one, two, games=20000, rounds=8):
    """The middle two thirds of many games with a fixed seed, and the share of games with the highest B in round 1 or 2."""
    rng = random.Random(1)
    runs = [in_b(game(rng, one, two, rounds)) for _ in range(games)]
    cols = [sorted(c) for c in zip(*runs)]
    early = sum(max(r[1], r[2]) == max(r) for r in runs) / games
    return [(c[games // 6], c[5 * games // 6]) for c in cols], early

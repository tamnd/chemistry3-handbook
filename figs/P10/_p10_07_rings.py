"""Rings of four invented trees that grew in the same summers. Used by the lab of the strips and by its answers."""

import random

YEARS = range(1930, 2021)
_rng = random.Random(1049)
# The summers: a width for each year, in millimetres, now and then a very dry one
SUMMER = {y: _rng.choice([1.7, 2.0, 3.6, 4.2, 4.6, 5.0, 5.4, 6.2, 6.6]) for y in YEARS}
# strip: (first year, last year, bark on the last ring, growth of this tree against the mean)
TREES = {"K": (1953, 1982, False, 1.04), "L": (1991, 2020, True, 0.97), "M": (1934, 1963, True, 0.94), "N": (1972, 2001, True, 1.02)}


def widths(name):
    first, last, _, growth = TREES[name]
    r = random.Random("strip " + name)
    return [round(SUMMER[y] * growth * r.uniform(0.94, 1.06), 2) for y in range(first, last + 1)]


def likeness(a, b, shift):
    """Correlation of the shared rings when strip b begins shift rings after strip a, or None below eight shared rings."""
    pairs = [(a[i + shift], b[i]) for i in range(len(b)) if 0 <= i + shift < len(a)]
    if len(pairs) < 8:
        return None
    n = len(pairs)
    ma, mb = sum(p[0] for p in pairs) / n, sum(p[1] for p in pairs) / n
    return sum((x - ma) * (y - mb) for x, y in pairs) / (sum((x - ma) ** 2 for x, _ in pairs) * sum((y - mb) ** 2 for _, y in pairs)) ** 0.5


def best(old, young):
    """The two best places of a younger strip on an older one: (likeness, shift)."""
    a, b = widths(old), widths(young)
    s = [(likeness(a, b, k), k) for k in range(1, len(a))]
    return sorted((x for x in s if x[0] is not None), reverse=True)[:2]


# The strips fit in one place only, with a clear lead over the second best place
for _old, _young in (("M", "K"), ("K", "N"), ("N", "L")):
    (_c1, _k1), (_c2, _) = best(_old, _young)
    assert _k1 == TREES[_young][0] - TREES[_old][0] and _c1 > 0.93 and _c2 < 0.5, (_old, _young, best(_old, _young))

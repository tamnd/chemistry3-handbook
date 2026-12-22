"""Shared by two figures of F4 Chapter 5: eight drawings of molecules C6H14, for the problem and for its answer.

A drawing is a list of steps: (atom to start from, direction in degrees). Atom 0 is the first one, and each step adds one.
"""

from _f4_skel import MARK, page, ray

L = 0.72
EIGHT = {
    "A": ((0, 30), (1, -30), (2, 30), (3, -30), (4, 30)),
    "B": ((0, -30), (1, 30), (2, -30), (3, 30), (1, 270)),
    "C": ((0, 150), (0, 30), (2, 90), (0, 270), (4, -30)),
    "D": ((0, 30), (1, -30), (2, -90), (3, -30), (4, 30)),
    "E": ((0, 150), (0, 270), (0, 30), (3, 90), (3, -30)),
    "F": ((0, 210), (0, -30), (0, 90), (3, 30), (4, 90)),
    "G": ((0, 30), (1, -30), (2, 30), (3, -30), (2, 270)),
    "H": ((0, 60), (1, 120), (2, 60), (3, 120), (3, 0)),
}
WAYS = {"hexane": "AD", "2-methylpentane": "BFH", "3-methylpentane": "CG", "2,3-dimethylbutane": "E"}


def neighbours(steps):
    out = {k: [] for k in range(len(steps) + 1)}
    for k, (a, _) in enumerate(steps, 1):
        out[a].append(k)
        out[k].append(a)
    return out


def tree(steps):
    """A name for the skeleton that does not depend on how it is drawn: the least of its names from each atom."""
    n = neighbours(steps)

    def name(a, back):
        return "(" + "".join(sorted(name(b, a) for b in n[a] if b != back)) + ")"

    return min(name(a, None) for a in n)


def longest(steps):
    """The atoms of a longest chain."""
    n = neighbours(steps)

    def far(a, back):
        return [a, *max((far(b, a) for b in n[a] if b != back), key=len, default=[])]

    return far(far(0, None)[-1], None)


for name, signs in WAYS.items():
    assert len({tree(EIGHT[s]) for s in signs}) == 1, name
assert len({tree(s) for s in EIGHT.values()}) == 4 and all(len(s) == 5 for s in EIGHT.values())


def draw(c, sign, p, chain=False):
    """The drawing with its middle at p, and its longest chain in colour."""
    at = [(0.0, 0.0)]
    for a, deg in EIGHT[sign]:
        at.append(ray(at[a], deg, L))
    x, y = zip(*at, strict=True)
    dx, dy = p[0] - (min(x) + max(x)) / 2, p[1] - (min(y) + max(y)) / 2
    at = [(u + dx, v + dy) for u, v in at]
    on = longest(EIGHT[sign]) if chain else []
    for k, (a, _) in enumerate(EIGHT[sign], 1):
        red = a in on and k in on
        c.segment(at[a], at[k], width=2.2 if red else 1.0, color=MARK if red else "ink")
    return len(on)


__all__ = ["EIGHT", "MARK", "WAYS", "draw", "page"]

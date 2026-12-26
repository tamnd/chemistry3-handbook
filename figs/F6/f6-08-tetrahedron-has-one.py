"""F6, Chapter 8, fig:smo-tetrahedron. The same four neighbours in space, drawn in two ways, and the turn that makes them agree."""

from _f6_08 import ALL, FULL, SOURCE, TETRA, canvas, figure, math, say, solid


def cross(a, b):
    return (a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0])


def about(p, axis, angle):
    """A point turned about an axis of length 1 through the middle."""
    a = math.radians(angle)
    n, d = cross(axis, p), sum(u * v for u, v in zip(axis, p, strict=True))
    return tuple(p[i] * math.cos(a) + n[i] * math.sin(a) + axis[i] * d * (1 - math.cos(a)) for i in range(3))


KINDS = ("Cl", "Cl", "H", "H")
# the second drawing: the corners 0 -> 2 -> 1 -> 0 change places, which is a turn of 120 degrees about corner 3
TURNED = [about(p, TETRA[3], -120) for p in TETRA]
PLACE = [min(range(4), key=lambda k: math.dist(p, TETRA[k])) for p in TURNED]
assert sorted(PLACE) == [0, 1, 2, 3] and PLACE != [0, 1, 2, 3] and all(math.dist(p, TETRA[k]) < 1e-9 for p, k in zip(TURNED, PLACE, strict=True))
SECOND = [KINDS[PLACE.index(k)] for k in range(4)]


@figure("f6-08-tetrahedron-has-one", size=(FULL, 1.95), aspect="auto", kind="drawing",
        alt="Two drawings of a carbon atom in the middle of a tetrahedron with two H and two Cl at the corners. On the left one Cl is at the top, on the right an H is at the top. A curved arrow with the word turn leads from the left one to the right one. At the right the text: the tetrahedron gives 1, the shelf has 1.")
def one(c):
    canvas(c, FULL, 1.95)
    assert SECOND[0] != KINDS[0]
    for x, kinds in ((1.9, KINDS), (7.0, SECOND)):
        solid(c, x, 2.1, 1.5, TETRA, kinds, turn=20, tilt=16, r=0.27, edges=ALL)
    c.path([(3.55 + 1.8 * t / 20, 3.1 + 0.5 * math.sin(math.pi * t / 20)) for t in range(21)], color=SOURCE, width=1.4, arrow="->")
    say(c, 4.45, 4.0, "turn", color=SOURCE)
    say(c, 4.45, 2.3, "the same thing")
    say(c, 9.4, 3.0, [r"the tetrahedron gives \textbf{1}", r"the shelf has \textbf{1}"], pos="right")

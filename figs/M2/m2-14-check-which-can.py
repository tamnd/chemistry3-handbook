"""M2, Chapter 14, fig:flp-check-can. Four crystals: which of them can give a voltage when they are pressed? A caesium chloride, B barium titanate in the cold,
C an element such as silicon, D zinc sulfide."""

from _m2_14 import (
    BACK,
    FULL,
    MAIN,
    MARK,
    figure,
    math,
    np,
    page,
    say,
    tint,
)

BLUE, RED, GOLD, GREY = "#1D4ED8", "#BE123C", "#B45309", "#4B5563"


def flat(p, at, k):
    """A view from the front, a little from the right and from above."""
    t, s = math.radians(24), math.radians(16)
    x, z = p[0] * math.cos(t) - p[1] * math.sin(t), p[0] * math.sin(t) + p[1] * math.cos(t)
    return at[0] + k * x, at[1] + k * (p[2] * math.cos(s) + z * math.sin(s))


def cube(c, at, k, corner, faces, middle, shift):
    here = [np.array((a, b, d)) - 0.5 for a in (0, 1) for b in (0, 1) for d in (0, 1)]
    for i, p in enumerate(here):
        for q in here[i + 1:]:
            if abs(np.abs(p - q).sum() - 1) < 1e-9:
                c.segment(flat(p, at, k), flat(q, at, k), color="muted", width=0.8, layer=BACK)
    for p in here:
        c.circle(flat(p, at, k), 0.17, color="ink", width=0.6, fill=tint(corner, 0.45), layer=MAIN)
    for p in faces:
        c.circle(flat(p, at, k), 0.14, color="ink", width=0.6, fill=tint(RED, 0.55), layer=MAIN)
    c.circle(flat((0, 0, shift), at, k), 0.21 if not shift else 0.13, color="ink", width=0.6, fill=tint(middle, 0.3), layer=MARK)


def pair(c, at, k, left, right):
    """Two neighbours with their other neighbours, each one a tetrahedron, the two turned against each other."""
    r = 2 * math.sqrt(2) / 3
    for s, ink, other in ((-1, left, right), (1, right, left)):
        for n in range(3):
            a = math.radians(120 * n + (90 if s > 0 else -90) + 38)
            p = (s * (0.5 + 1 / 3), r * math.cos(a), r * math.sin(a))
            c.segment(flat((s * 0.5, 0, 0), at, k), flat(p, at, k), color="ink", width=1.8, layer=BACK)
            c.circle(flat(p, at, k), 0.17, color="ink", width=0.6, fill=tint(other, 0.4), layer=MAIN)
    c.segment(flat((-0.5, 0, 0), at, k), flat((0.5, 0, 0), at, k), color="ink", width=1.8, layer=BACK)
    for s, ink in ((-1, left), (1, right)):
        c.circle(flat((s * 0.5, 0, 0), at, k), 0.17, color="ink", width=0.6, fill=tint(ink, 0.4), layer=MARK)


@figure("m2-14-check-which-can", size=(FULL, 1.75), kind="crystal",
        alt="Four drawings with letters. A, a cube with equal ions at the corners and another ion in the middle. B, a cube with ions at the corners and on the faces and a small ion a little above the middle. C, two bonded atoms with "
            "three more neighbours each, all of one kind. D, the same with two kinds of atoms that take turns.")
def which(c):
    page(c, FULL, 1.75)
    f = [np.array(p) for p in ((0.5, 0, 0), (-0.5, 0, 0), (0, 0.5, 0), (0, -0.5, 0), (0, 0, 0.5), (0, 0, -0.5))]
    cube(c, (1.8, 2.45), 1.85, GOLD, [], BLUE, 0)
    cube(c, (5.1, 2.45), 1.85, GOLD, f, BLUE, 0.13)
    pair(c, (8.4, 2.5), 1.35, GREY, GREY)
    pair(c, (11.8, 2.5), 1.35, BLUE, GOLD)
    for x, name in ((1.8, "A"), (5.1, "B"), (8.4, "C"), (11.8, "D")):
        say(c, x, 0.4, name)

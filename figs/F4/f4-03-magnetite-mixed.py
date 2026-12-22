"""F4, Chapter 3, fig:sal-magnetite. The surroundings of iron in magnetite, Fe3O4, from COD entry 9002673: a cubic cell
with the edge 8.3851 angstrom, space group F d -3 m with the origin at the centre of symmetry, iron at 1/8 and 1/2, and
oxygen at u = 0.2534. The piece is one tetrahedral place and two of the octahedral places that share a corner with it."""

import itertools

import numpy as np
from _f4_tags import COUNT, MARK

from chb.figlib import WIDE, crystal, figure
from chb.figlib import elements as el

A, U = 8.3851, 0.2534
CENTRES = [np.array(p, float) for p in itertools.product((0, 0.5), repeat=3) if sum(p) in (0, 1)]
HOLES = np.array([(U, U, U), (U, 0.25 - U, 0.25 - U), (0.25 - U, U, 0.25 - U), (0.25 - U, 0.25 - U, U)])
OXYGEN = [p + t + n for p in np.vstack([HOLES, -HOLES]) for t in CENTRES for n in itertools.product((-1, 0, 1), repeat=3)]
FOUR = (np.array((0.125, 0.125, 0.125)),)
SIX = (np.array((0.5, 0.25, 0.25)), np.array((0.25, 0.5, 0.25)))


def around(p, n, length):
    """The n nearest oxygens. All n must have the same distance, in angstrom, and the next one must be far away."""
    near = sorted((round(A * float(np.linalg.norm(q - p)), 4), tuple(np.round(q, 5))) for q in OXYGEN)
    assert near[0][0] == near[n - 1][0] == length and near[n][0] > length + 1
    return [q for _, q in near[:n]]


GROUPS = [(p, around(p, 4, 1.8648)) for p in FOUR] + [(p, around(p, 6, 2.0682)) for p in SIX]
BALLS = sorted({q for _, g in GROUPS for q in g})
assert len(BALLS) == 4 + 6 + 6 - 3                # one oxygen in all three groups, and one more in both groups of six
MIDDLE = np.mean([p for p, _ in GROUPS], axis=0)


@figure("f4-03-magnetite-mixed", size=(WIDE, 2.7), kind="crystal", view=(172, 30),
        alt="A piece of the crystal of magnetite. One iron ion has four oxide ions around it, at the corners of a "
            "tetrahedron. Two other iron ions have six oxide ions each, at the corners of two octahedra with a common "
            "edge. All three groups share one oxide ion. The text says: four neighbours, iron(III); six neighbours, "
            "iron(II) and iron(III), one to one.")
def magnetite_mixed(c):
    def at(p):
        return A * (np.asarray(p) - MIDDLE)

    parts = [(float(c.camera.depth(at(q))), 1, ("O", at(q))) for q in BALLS]
    thin = []
    solid = [(at(q), 0.36) for q in BALLS] + [(at(p), 0.52) for p, _ in GROUPS]
    for k, (p, group) in enumerate(GROUPS):
        colour = COUNT if k == 0 else MARK
        parts.append((float(c.camera.depth(at(p))), 1, ("Fe", at(p))))
        longest = 1.1 * min(np.linalg.norm(np.subtract(q, r)) for q, r in itertools.combinations(group, 2))
        for q, r in itertools.combinations(group, 2):
            if np.linalg.norm(np.subtract(q, r)) < longest:
                thin += crystal._pieces(c, at(q), at(r), colour, 0.8, solid)
        for q in group:
            parts += crystal._pieces(c, at(p), at(q), colour, 2.0, solid)
    for _, kind, what in thin + sorted(parts, key=lambda t: t[:2]):      # the thin edges lie behind all
        if kind:
            el.atom(c, c.P(what[1]), what[0], r=0.52 if what[0] == "Fe" else 0.36)
        else:
            p, q, colour, width = what
            c.segment(c.P(p), c.P(q), color=colour, width=width)
    right = max(float(c.P(at(q))[0]) for q in BALLS) + 0.75
    for y, colour, words in ((2.2, MARK, ("six neighbours:", "iron(II) and iron(III),", "one to one")),
                             (-1.2, COUNT, ("four neighbours:", "iron(III)"))):
        for k, line in enumerate(words):
            c.text((right, y - 0.5 * k), line, pos="right", gap=0, color=colour)

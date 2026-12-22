"""P1, Chapter 11, fig:sha-small-ring. Propane bends as it likes, and the ring of cyclopropane has no choice."""

from chb.figlib import WIDE, domains, figure, molecules

RING = molecules.structure("structures/cyclopropane.yaml")
FREE = molecules.structure("structures/methane.yaml")
assert round(domains.angle(RING, 1, 2, 3), 1) == 60.0
assert round(domains.angle(RING, 4, 1, 5), 1) == 114.5
assert round(domains.angle(FREE, 2, 1, 3), 1) == 109.5


@figure("p1-11-small-ring", size=(WIDE, 2.2), panels=2, share=False, kind="molecule-3d",
        alt="Left, a molecule of methane with an angle of 109.5 degrees between two bonds. Right, a molecule of cyclopropane: "
            "three carbon atoms in a triangle with 60 degrees at each corner, and two hydrogen atoms on each carbon, one "
            "above and one below the ring, with 114.5 degrees between them.")
def small_ring(a, b):
    domains.molecule(a, FREE, turn=125, tilt=12, scale=0.85, lobes=(), angles=[(3, 1, 4, r"109.5^\circ", 0.75)])
    a.caption = "methane"
    domains.molecule(b, RING, turn=28, tilt=12, scale=0.95, lobes=(), angles=[(1, 2, 3, r"60^\circ", 0.45), (4, 1, 5, r"114.5^\circ", 0.75)])
    b.caption = "cyclopropane"

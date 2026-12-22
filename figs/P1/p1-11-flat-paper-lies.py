"""P1, Chapter 11, fig:sha-flat-paper-lies. Methane as a cross on paper, and the molecule."""

from chb.figlib import WIDE, domains, figure, molecules

METHANE = molecules.structure("structures/methane.yaml")
assert round(domains.angle(METHANE, 2, 1, 3), 1) == 109.5


@figure("p1-11-flat-paper-lies", size=(WIDE, 2.0), panels=2, share=False, kind="structure",
        alt="Left the drawing of methane on paper: a C with four H in a cross, and the angle between two bonds is 90 "
            "degrees. Right a model of the molecule: the four H point to the corners of a tetrahedron, and the angle "
            "between two bonds is 109.5 degrees.")
def flat_paper_lies(a, b):
    d = molecules.lewis(a, METHANE, bond=1.25)
    p = [d.at[0], *d.at[1:]]
    right, up = max(p[1:], key=lambda q: q[0]), max(p[1:], key=lambda q: q[1])
    a.angle(p[0], right, up, r"90^\circ", r=17)
    a.caption = "the drawing"
    domains.molecule(b, METHANE, turn=20, tilt=10, scale=1.35, angles=[(2, 1, 4)])
    b.caption = "the molecule"

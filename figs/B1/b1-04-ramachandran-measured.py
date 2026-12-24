"""B1, Chapter 4, fig:pep-measured. The 74 pairs of angles of ubiquitin on the map for a residue with a side chain."""

from _b1 import STRUT, page
from _b1_04 import angles, backbone, bumps, ramachandran
from chb.figlib import WIDE, figure


@figure("b1-04-ramachandran-measured", size=(WIDE, 3.5), kind="graph",
        alt="The map for a residue with a side chain, phi across and psi up, with 74 points. About forty lie in the upper left window, near minus 110 and "
            "plus 135. About twenty-five lie in the window at the left below the middle, near minus 65 and minus 40. Seven lie on the right half, "
            "and four of these are rings for glycine. One more ring is near minus 80 and minus 10.")
def draw(c):
    page(c, WIDE, 3.5)
    at, (_, name) = ramachandran(c, 1.3, 1.25, 6.9, "side"), backbone()
    pairs = angles()
    assert len(pairs) == 74 and sum(name[i] == "Gly" for i in pairs) == 5 and sum(p > 0 for p, _ in pairs.values()) == 7
    assert sum(not bumps(*pairs[i], name[i] == "Gly") for i in pairs) == 65
    for i, (phi, psi) in pairs.items():
        ring = name[i] == "Gly"
        c.circle(at(phi, psi), 0.105 if ring else 0.07, n=30, fill="white" if ring else "ink", color="ink", width=1.4 if ring else 0.4)
    c.circle((8.75, 6.6), 0.07, n=30, fill="ink", color="ink", width=0.4)
    c.text((8.85, 6.6), STRUT + "a residue", pos="right", gap=2)
    c.circle((8.75, 6.05), 0.105, n=30, fill="white", color="ink", width=1.4)
    c.text((8.85, 6.05), STRUT + "glycine", pos="right", gap=2)

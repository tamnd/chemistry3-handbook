"""B1, Chapter 4, fig:pep-glycine. The seven residues of ubiquitin with a positive φ on the map for glycine."""

from _b1 import STRUT, page
from _b1_04 import angles, backbone, ramachandran
from chb.figlib import WIDE, figure

WORDS = {10: (112, 28), 35: (112, 4), 46: (15, 62), 47: (5, 34), 60: (100, 62), 64: (15, 8), 75: (150, 126)}    # the middle of each name


@figure("b1-04-glycine-goes-anywhere", size=(WIDE, 3.5), kind="graph",
        alt="The map for glycine, phi across and psi up, with seven points on its right half. Four rings are glycine: Gly 10 at 77 and 17, Gly 35 at 81 and "
            "5, Gly 47 at 62 and 22, Gly 75 at 120 and 126. Three full points are Ala 46 at 48 and 46, Asn 60 at 58 and 45, Glu 64 at 67 and 19.")
def draw(c):
    page(c, WIDE, 3.5)
    at, (_, name) = ramachandran(c, 1.3, 1.25, 6.9, "glycine"), backbone()
    seven = {i: p for i, p in angles().items() if p[0] > 0}
    assert sorted(seven) == sorted(WORDS) and sum(name[i] == "Gly" for i in seven) == 4
    for i, p in seven.items():
        ring = name[i] == "Gly"
        q = at(*WORDS[i])
        if i != 75:
            c.segment(at(*p), (q[0] + (0.5 if q[0] < at(*p)[0] else -0.5), q[1]), color="ink", width=0.6)
        c.circle(at(*p), 0.105 if ring else 0.075, n=30, fill="white" if ring else "ink", color="ink", width=1.4 if ring else 0.4)
        c.text(q, f"{name[i]} {i}")
    c.text((8.7, 6.6), STRUT + "ring: glycine", pos="right", color="mutedtext", gap=0)

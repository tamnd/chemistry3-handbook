"""F4, Chapter 11, fig:han-problem-pairs. Six pairs of drawings: the same substance, mirror images, or neither?"""

import numpy as np
from _f4_06 import cross
from _f4_11 import centre, centres, drawn, e_or_z, in_cross, letter, order, page, tint, turns
from _f4_skel import skeleton

from chb.figlib import FULL, figure, molecules

COLOURS = "real"
HALO = ({"Br": (90, "-"), "Cl": (330, "-"), "F": (232, "w"), "H": (188, "h")}, {"Br": (210, "-"), "Cl": (90, "-"), "F": (352, "w"), "H": (308, "h")})


def turned(mol, deg):
    """The molecule turned on the paper. No wedge changes."""
    a = np.radians(deg)
    m = np.array([[np.cos(a), np.sin(a)], [-np.sin(a), np.cos(a)]])
    mol = mol.copy() if hasattr(mol, "copy") else mol
    mol.xy = [tuple(np.asarray(p, float) @ m) for p in mol.xy]
    return mol


def two_rungs(c, x, y, ways, top, bottom):
    cross(c, (x, y + 0.4), [("H", "OH") if w == "right" else ("OH", "H") for w in ways], top, bottom, arm=0.68, step=0.8, end=0.68)


@figure("f4-11-problem-same-or-other-hand", size=(FULL, 3.6), aspect="auto", kind="structure",
        alt="Six pairs. A: two wedge drawings with Br, Cl, F and H. B: limonene twice, the second turned on the paper. C: two crosses with CHO above "
            "and CH3 below, OH right and right, and OH left and right. D: two crosses with CH3 at both ends, OH right and right, and OH left and "
            "left. E: but-2-ene, CH3 groups on opposite sides and on the same side. F: a cross with COOH above, H right, CH3 below and OH left, and "
            "a cross with OH above, COOH right, H below and CH3 left.")
def problem_same_or_other_hand(c):
    page(c, FULL, 3.6)
    w, h = 6.68, 3.02
    at = {n: (0.07 + w * (k % 2), 9.1 - h * (k // 2)) for k, n in enumerate("ABCDEF")}
    for n, (x, y) in at.items():
        c.rounded_rect(x + 0.05, y - h + 0.1, x + w - 0.05, y, 0.12, color="muted", fill=tint("#475569", 0.96), width=0.6)
        c.text((x + 0.3, y - 0.3), rf"\textbf{{{n}}}")

    def places(n):
        x, y = at[n]
        return [(x + 1.9, y - 1.5), (x + 4.9, y - 1.5)]

    assert drawn(HALO[0]) == drawn(HALO[1])                                                  # A: the same
    for p, g in zip(places("A"), HALO):
        centre(c, (p[0], p[1] - 0.05), g, size=0.75, ranks=False)
    one, two = molecules.structure("structures/limonene-r.yaml"), molecules.structure("structures/limonene-s.yaml")
    assert letter(one, centres(one)[0]) != letter(two, centres(two)[0])                      # B: mirror images
    skeleton(c, one, places("B")[0], 0.5)
    skeleton(c, turned(two, 180), places("B")[1], 0.5)
    sugar, diol = "O=CC(O)C(O)C", "CC(O)C(O)C"
    ends = {"C": (sugar, (2, 3, 5, 7), ("right", "right"), ("left", "right"), "CHO", "CH3"),
            "D": (diol, (1, 2, 4, 6), ("right", "right"), ("left", "left"), "CH3", "CH3")}
    got = {}
    for n, (smiles, chain, a, b, top, bottom) in ends.items():
        got[n] = in_cross(smiles, chain, a), in_cross(smiles, chain, b)
        for p, ways in zip(places(n), (a, b)):
            two_rungs(c, p[0], p[1], ways, top, bottom)
    assert got["C"][0][0] != got["C"][1][0] and got["C"][0][1] == got["C"][1][1]             # C: neither
    assert got["D"][0] == got["D"][1][::-1] and got["D"][0][0] != got["D"][0][1]             # D: the same, read from the other end
    names = [e_or_z(molecules.structure(f), 2, 3) for f in ("structures/2e-but-2-ene.yaml", "structures/2z-but-2-ene.yaml")]
    assert names == ["E", "Z"]                                                               # E: neither
    skeleton(c, molecules.structure("structures/2e-but-2-ene.yaml"), places("E")[0], 0.62)
    skeleton(c, molecules.structure("structures/2z-but-2-ene.yaml"), places("E")[1], 0.62)
    first = {"COOH": (0, 1, -0.8), "H": (1, 0, 0.8), "CH3": (0, -1, -0.8), "OH": (-1, 0, 0.8)}
    second = {"OH": (0, 1, -0.8), "COOH": (1, 0, 0.8), "H": (0, -1, -0.8), "CH3": (-1, 0, 0.8)}
    a, b = (turns([d[k] for k in order(tuple(d))]) for d in (first, second))
    assert a == "S" and b == "R"                                                             # F: mirror images
    (x1, y1), (x2, y2) = places("F")
    cross(c, (x1, y1), [("OH", "H")], "COOH", "CH3", arm=0.72, end=0.8)
    cross(c, (x2, y2), [("CH3", "COOH")], "OH", "H", arm=0.72, end=0.8)

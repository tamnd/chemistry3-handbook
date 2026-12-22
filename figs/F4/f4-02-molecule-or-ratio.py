"""F4, Chapter 2, fig:sym-molecule-or-ratio. A molecule of glucose has an end, and a piece of salt has none at the edge of the picture."""

from _f4_signs import MARK, MINUS, STRUT, page
from _f4_skel import sticks

from chb.figlib import FULL, figure, molecules
from chb.figlib import elements as el

COLOURS = "real"
GLUCOSE = molecules.structure("structures/beta-d-glucose.yaml")
assert GLUCOSE.formula == "C6H12O6"
X0, X1, Y0, Y1 = 7.5, 13.2, 1.25, 4.75


@figure("f4-02-molecule-or-ratio", size=(FULL, 2.1), aspect="auto", kind="particles",
        alt="On the left a model of one molecule of glucose, with a line drawn all round it: 24 atoms, and there it ends. On the right "
            "sodium and chloride ions in rows, and an arrow at each of the four sides: the rows go on, and no pair of ions stands apart from the others.")
def molecule_or_ratio(c):
    page(c, FULL, 2.1)
    sticks(c, GLUCOSE, (3.2, 3.0), scale=0.52, tilt=20)
    c.rounded_rect(0.35, 1.25, 6.05, 4.75, 0.9, color=MARK, width=1.8, dash="dashed")
    r, s = 0.36, 0.76
    n = {"Na": 0, "Cl": 0}
    for i in range(7):
        for j in range(4):
            a = "Na" if (i + j) % 2 else "Cl"
            n[a] += 1
            el.atom(c, (X0 + 0.57 + s * i, Y0 + 0.6 + s * j), a, r=r * (0.8 if a == "Na" else 1.03), charge=1 if a == "Na" else -1,
                    size="scriptsize")
    assert n["Na"] == n["Cl"] == 14
    for x, u in ((X0 + 0.05, -0.35), (X1 - 0.05, 0.35)):
        c.arrow((x, 3.0), (x + u, 3.0), color=MINUS, width=1.4)
    for y, v in ((Y1 - 0.18, 0.35), (Y0 + 0.12, -0.35)):
        c.arrow((X0 + 2.85, y), (X0 + 2.85, y + v), color=MINUS, width=1.4)
    c.text((3.2, 0.42), STRUT + "it ends here: count the atoms", color=MARK)
    c.text((10.35, 0.42), STRUT + "no end: give the ratio", color=MINUS)

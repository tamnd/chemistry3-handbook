"""F7, Chapter 6, fig:chr-c2h. trans-1,2-Dichloroethene with its elements, and the table of C2h from the table of C2."""

from _f7 import INVERSION, MIRROR, SAME, TURN, mark, page
from _f7_06 import HEAD, ROWS, molecules, move, numbers, row, square, tint

from chb.figlib import FULL, elements, figure
from chb.molecule import solid


@figure("f7-06-c2h-from-two-signs", size=(FULL, 2.5), kind="drawing",
        alt="Left the flat molecule trans-1,2-dichloroethene in the plane of the page, inside a broken orange frame for the mirror in its plane. In the middle of the double bond is the sign of a half turn whose axis points at the reader, with a small ring for the centre. Right the table of C2h with four frames: the table of C2 stands in the upper left, the same numbers stand beside it and under it, and at the lower right the numbers have the opposite sign.")
def two_signs(c):
    page(c, FULL, 2.5)
    mol = molecules.structure("structures/e-1-2-dichloroethene.yaml")
    atoms, xyz = solid(mol)
    at, s = (2.75, 3.35), 1.0
    names = [a.symbol for a in atoms.atoms]
    place = [(at[0] + s * p[0], at[1] + s * p[1]) for p in xyz]
    assert max(abs(p[2]) for p in xyz) < 1e-6
    square(c, (0.3, 1.25), (5.2, 5.45), color=MIRROR, fill=tint(MIRROR, 0.93), width=1.1, dash="dashed")
    for b in atoms.bonds:
        p, q = place[b.a], place[b.b]
        if {names[b.a], names[b.b]} == {"C"}:
            for d in (-0.07, 0.07):
                c.segment((p[0], p[1] + d), (q[0], q[1] + d), width=1.3)
        else:
            c.segment(p, q, width=1.3)
    for n, p in zip(names, place, strict=True):
        elements.atom(c, p, n, {"Cl": 0.36, "C": 0.27, "H": 0.2}[n])
    mark(c, at, 2, r=0.26)
    c.circle(at, 0.33, color=INVERSION, width=1.2)
    c.label((at[0] + 0.05, at[1] + 0.75), "C_2", pos="center", color=TURN, size="small")
    c.label((at[0], at[1] - 0.65), "i", pos="center", color=INVERSION, size="small")
    c.label((0.85, 1.65), r"\sigma_\mathrm{h}", pos="center", color=MIRROR, size="small")
    c.text((2.75, 0.6), "all atoms in the plane", size="small")
    lines, x, y, w, h = ROWS["C2h"], 7.6, 5.1, 1.35, 0.92
    small = {"A": (1, 1), "B": (1, -1)}
    for r, v in lines.items():
        sign = 1 if r[-1] == "g" else -1
        assert v == small[r[0]] + tuple(sign * n for n in small[r[0]])
    for a, b, color in ((0, 0, TURN), (0, 1, TURN), (1, 0, TURN), (1, 1, INVERSION)):
        square(c, (x + 2 * w * b + 0.06, y - 2 * h * (a + 1) + 0.06), (x + 2 * w * (b + 1) - 0.06, y - 2 * h * a - 0.06), color=color, fill=tint(color, 0.88), width=1.2)
    numbers(c, x, y, list(lines.values()), cell=(w, h), side=[row(r) for r in lines], heads=[move(n, k) for k, n in HEAD["C2h"]], head_colours=(SAME, TURN, INVERSION, MIRROR))
    c.text((x + w, 0.95), "the table of $\\mathrm{C_2}$", size="small")
    c.text((x + 3 * w, 0.95), "the sign of $i$", size="small")

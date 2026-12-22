"""F4, Chapter 10, fig:rin-h. 1H-pyrrole, 7H-purine and 9H-purine: which nitrogen holds the hydrogen."""

from chb.figlib import FULL, figure, molecules

from _f4_hetero import PURINE, inside, nine, purine, tip, way
from _f4_ring import MARK, MINUS, molecule, page

PYRROLE = molecules.structure("structures/pyrrole.yaml")
SEVEN = molecules.structure("structures/purine.yaml")
NINE = molecules.structure("structures/purine-9h.yaml")
assert [[k for k in (1, 3, 7, 9) if m.atoms[PURINE[k - 1] - 1].h] for m in (SEVEN, NINE)] == [[7], [9]]
assert SEVEN.formula == NINE.formula == "C5H4N4"


@figure("f4-10-h-in-the-name", size=(FULL, 2.1), aspect="auto", kind="structure",
        alt="Three rings. 1H-pyrrole: the nitrogen at place 1 has a hydrogen. 7H-purine: of the nitrogen atoms at 1, 3, 7 and 9 the one at 7 has a "
            "hydrogen. 9H-purine: the one at 9 has it.")
def h_in_the_name(c):
    page(c, FULL, 2.1)
    w = way(PYRROLE)
    d = molecule(c, tip(PYRROLE, w[0], w), (1.8, 3.1), bond=0.95, around=w)
    inside(c, d, {w[0]: "1"}, w, MINUS)
    c.text((1.8, 1.0), r"\strut \textbf{1\textit{H}-pyrrole}", color=MARK)
    c.text((1.8, 0.45), r"\strut H at place 1", color=MINUS)
    for mol, k, x in ((SEVEN, 7, 6.1), (NINE, 9, 10.8)):
        d = molecule(c, purine(mol, PURINE), (x, 3.1), bond=0.95, around=PURINE)
        ink = {n: MINUS if i == k else "mutedtext" for i, n in enumerate(PURINE, 1)}
        nine(c, d, PURINE, ink, ink, which=(1, 3, 7, 9))
        c.text((x, 1.0), rf"\strut \textbf{{{k}\textit{{H}}-purine}}", color=MARK)
        c.text((x, 0.45), rf"\strut H at place {k}", color=MINUS)

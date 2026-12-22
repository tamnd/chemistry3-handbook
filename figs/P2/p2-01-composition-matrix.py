"""P2, Chapter 1, fig:eqp-composition-matrix. The atoms of four substances as a table with a row for each element."""

import os

from chb.figlib import FULL, figure, tint
from chb.figlib import chem as ch
from chb.figlib import models, molecules
from chb.figlib import elements as el

COLOURS = "real"   # dark mode of the site keeps them

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..")
ETHANOL = molecules.structure(os.path.join(ROOT, "structures", "ethanol.yaml"))
ALT = ("A table. The columns are ethanol, oxygen, carbon dioxide and water, each with its molecule on top. The rows are "
       "C: 2, 0, 1, 0; H: 6, 0, 0, 2; O: 1, 2, 2, 1. The column of ethanol is framed as one molecule of ethanol, and the "
       "row of hydrogen as the hydrogen atoms. To the right stands the sum of each row, which is zero.")
SPECIES = ["C2H5OH", "O2", "CO2", "H2O"]
NU = [-1, -3, 2, 3]


@figure("p2-01-composition-matrix", size=(FULL, 2.75), alt=ALT, kind="drawing")
def composition_matrix(c):
    xs, dy = [1.9, 4.0, 5.9, 7.7], 0.8
    c.rounded_rect(xs[0] - 0.5, -2.0, xs[0] + 0.5, 0.4, 0.12, color=None, fill=tint("ink", 0.88))
    c.rounded_rect(1.0, -dy - 0.33, 8.4, -dy + 0.33, 0.12, color="accent", fill=None, width=1.2)
    models.molecule(c, ETHANOL, turn=45, tilt=25, scale=0.46, at=(xs[0], 1.75))
    for x, s in zip(xs, SPECIES, strict=True):
        if s != "C2H5OH":
            ch.molecule(c, (x, 1.75), s, r=0.28)
        c.label((x, 0.75), ch.tex(s), pos="center")
    for i, e in enumerate(("C", "H", "O")):
        y = -dy * i
        el.atom(c, (0.05, y), e, r=0.22, show="mark")
        c.label((0.55, y), rf"\mathrm{{{e}}}", pos="center")
        row = [ch.atoms_of(s)[e] for s in SPECIES]
        assert sum(a * n for a, n in zip(row, NU, strict=True)) == 0
        for x, a in zip(xs, row, strict=True):
            c.label((x, y), str(a), pos="center")
        terms = "".join((" + " if k else "") + (str(a) if a > 1 else "") + rf"\nu_{j + 1}"
                        for k, (j, a) in enumerate((j, a) for j, a in enumerate(row) if a))
        c.label((9.0, y), terms + " = 0", pos="right", gap=0)
    c.text((9.0, 0.75), "nothing is lost", pos="right", gap=0)
    for j, x in enumerate(xs):
        c.label((x, -2.4), rf"\nu_{j + 1}", color="muted", pos="center")

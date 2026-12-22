"""F4, Chapter 11, fig:han-problem-records. Menthol and ascorbic acid with wedges, for a problem with the records of PubChem."""

import numpy as np
from _f4_06 import polar
from _f4_11 import centres, letter, note, page
from _f4_skel import skeleton

from chb.figlib import WIDE, figure, molecules

COLOURS = "real"


@figure("f4-11-problem-two-records", size=(WIDE, 1.95), aspect="auto", kind="structure",
        alt="Wedge drawings of the menthol of peppermint and of vitamin C. In menthol the numbers 1, 2 and 5 stand at the centres. In ascorbic acid "
            "the centre in the ring has the letter p and the centre in the side chain the letter q.")
def problem_two_records(c):
    page(c, WIDE, 1.95)
    for path, x, name, marks, want in (("structures/menthol-1r2s5r.yaml", 2.6, "menthol", {6: "1", 5: "2", 2: "5"}, "RSR"),
                                       ("structures/ascorbic-acid.yaml", 8.3, "ascorbic acid", {3: r"\emph{p}", 2: r"\emph{q}"}, "RS")):
        mol = molecules.structure(path)
        assert sorted(marks) == centres(mol) and "".join(letter(mol, n) for n in marks) == want
        d = skeleton(c, mol, (x, 2.75), 0.8)
        for n, s in marks.items():
            p = np.asarray(d.atom(n), float)
            v = polar({"1": 25, "2": -25, "5": 25, r"\emph{p}": 25, r"\emph{q}": 95}[s])
            c.text(tuple(p + 0.29 * v), s, color="accent", size="small")
        note(c, (x, 0.35), name)

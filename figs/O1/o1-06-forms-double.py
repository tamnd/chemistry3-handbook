"""O1, Chapter 6, fig:mir-doubles. The largest number of forms, 2 to the power n, against the number of centres."""

import math

from _o1_06 import ONE, page, words

from chb.figlib import FULL, figure, molecules, physics

W = 0.9 * FULL
NAMED = (("menthol", 3, "structures/menthol-1r2s5r.yaml"), ("glucose, open form", 4, "structures/glucose-open.yaml"),
         ("cholesterol", 8, "structures/cholesterol.yaml"), ("table sugar", 9, "structures/sucrose.yaml"))


@figure("o1-06-forms-double", size=(W, 2.75), aspect="auto", kind="graph",
        alt="Points on a straight line, with a scale at the left on which each step is a factor of two. One centre has 2 forms, menthol with three "
            "centres 8, the open form of glucose with four 16, cholesterol with eight 256, and table sugar with nine 512.")
def doubles(c):
    page(c, W, 2.75)
    f = physics.Frame(c, (0, 10), (0, 10), box=(1.6, 1.2, 10.2, 6.2))
    f.axes("", "", "", "", xticks=range(11), yticks=range(11), yticklabels=[str(2 ** k) if k < 10 else "1{,}024" for k in range(11)])
    c.segment(tuple(f(0, 0)), tuple(f(10, 10)), color="light", width=1.4)
    for n in range(11):
        c.circle(tuple(f(n, n)), 0.07, n=24, fill="white", color=ONE, width=1.0)
    for name, n, path in NAMED:
        mol = molecules.structure(path)
        assert sum(1 for a in mol.atoms if a.stereo) == n, (name, n)
        p = f(n, math.log2(2 ** n))
        c.circle(tuple(p), 0.12, n=30, fill=ONE, color="ink", width=0.7)
        c.text((p[0] + 0.25, p[1] - 0.18), rf"\strut {name}: {2 ** n}", pos="right", gap=0)
    words(c, 5.9, 0.35, "number of centres")
    c.text((0.15, 6.75), r"\strut largest number of forms", pos="right", gap=0)

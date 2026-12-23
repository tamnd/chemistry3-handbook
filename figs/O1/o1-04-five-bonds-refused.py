"""O1, Chapter 4, fig:psh-five-bonds. One arrow too few, and the carbon atom with ten electrons that it writes."""

import numpy as np

from _o1_04 import WRONG, bent, cross, lone, page, ring, state, step, way, words

from chb.figlib import FULL, figure

H = 1.95


@figure("o1-04-five-bonds-refused", size=(FULL, H), aspect="auto", kind="mechanism",
        alt="A hydroxide ion and chloromethane with only one arrow, from oxygen to carbon. On the right the particle that "
            "this arrow writes: a carbon atom with five lines, to OH, to chlorine and to three hydrogen atoms, with a cross "
            "and the words: five lines, 10 electrons.")
def five_bonds_refused(c):
    page(c, FULL, H)
    y = 2.45
    m = step("hydroxide-and-chloromethane")
    d, at = state(c, m, 1, 0.5, y, bond=1.1, letters=(3,), arrows=False)
    bent(c, lone(d, m, 1, 2, at(3)) + [0.08, -0.05], at(3) + [-0.3, -0.12], -0.4)
    way(c, d.box[2] + 0.5, y)
    p = np.array([9.6, y])
    for t, deg in (("HO", 180), ("H", 108), ("H", 36), ("Cl", -36), ("H", -108)):
        v = np.array([np.cos(np.radians(deg)), np.sin(np.radians(deg))])
        c.segment(p + 0.26 * v, p + 1.02 * v, color="ink", width=1.0)
        q = p + (1.4 if t == "HO" else 1.28) * v
        words(c, *q, t)
    words(c, *p, "C")
    ring(c, p, 0.3, WRONG, dash="dashed")
    cross(c, 12.3, y + 1.2)
    words(c, 9.6, 0.42, "five lines, 10 electrons", WRONG)

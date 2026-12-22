"""F1, Chapter 8, fig:vec-prob-angle. Formaldehyde on squared paper with the places of its atoms."""

import numpy as np
from _f1_08 import atom, between

from chb.figlib import WIDE, figure, models, molecules

C, O, H1, H2 = (np.array(p) for p in models.mo.solid(molecules.structure("structures/formaldehyde.yaml"))[1])
assert [round(float(v), 3) for v in (*C[:2], *O[:2], *H1[:2], *H2[:2])] == [0, 0, 1.205, 0, -0.588, -0.943, -0.588, 0.943]
assert round(between(H1, H2), 1) == 116.1 and round(float(np.linalg.norm(H1)), 3) == 1.111


@figure("f1-08-prob-angle", size=(WIDE, 2.5), kind="drawing",
        alt="Formaldehyde on squared paper. C is at 0, 0; O is at 1.205, 0; the two H are at minus 0.588, 0.943 and at minus 0.588, minus 0.943, in angstrom.")
def prob_angle(c):
    c.fixed = 1.0
    k = 2.05
    for x in np.arange(-1.0, 1.76, 0.25):
        c.segment((k * x, -k * 1.25), (k * x, k * 1.25), color="light", width=0.6)
    for y in np.arange(-1.25, 1.26, 0.25):
        c.segment((-k, k * y), (k * 1.75, k * y), color="light", width=0.6)
    for up in (0.09, -0.09):
        c.segment((0, up), (k * 1.205, up), color="ink", width=2.0)
    for h in (H1, H2):
        c.segment((0, 0), tuple(k * h[:2]), color="ink", width=2.2)
    for p, name, words, side in ((C, "C", "(0, 0)", "below right"), (O, "O", "(1.205, 0)", "below"), (H1, "H", "(−0.588, −0.943)", "right"),
                                 (H2, "H", "(−0.588, 0.943)", "right")):
        atom(c, k * p[:2], name, 0.3)
        c.text(tuple(k * p[:2]), words, pos=side, gap=11)

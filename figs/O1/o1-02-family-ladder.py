"""O1, Chapter 2, fig:drw-family-ladder. Boiling points of three families against the number of carbon atoms, from data/O1/families-nist.
The moving figure is interactive/family-slider."""

import itertools

from _o1_02 import FAMILY, STRUT, Graph, boiling, page, record, skeleton
from chb.figlib import FULL, figure

H = 3.2
B = boiling()


@figure("o1-02-family-ladder", size=(FULL, H), aspect="auto", kind="graph",
        alt="Boiling point in degrees Celsius against the number of carbon atoms. The alkanes climb from minus 162 to 216 for 1 to 12 carbon "
            "atoms. The alcohols lie higher, from 65 to 232 for 1 to 10. The acids lie highest, from 101 to 204 for 1 to 6. All three curves "
            "bend and come nearer to each other.")
def family_ladder(c):
    page(c, FULL, H)
    g = Graph(c, 1.35, 1.1, 8.2, 6.3, (0.5, 12.5), (-180, 260)).ticks(range(1, 13), range(-150, 251, 50), "carbon atoms in the chain", "boiling point in °C")
    for k, name in (("alkane", "alkanes"), ("alcohol", "alcohols"), ("acid", "acids")):
        pairs = sorted(B[k].items())
        assert all(q[1] > p[1] for p, q in itertools.pairwise(pairs)), k      # each step goes up
        g.line(pairs, FAMILY[k])
        g.dots(pairs, FAMILY[k])
    for y, k, name, file in ((6.5, "acid", "acids", "butanoic-acid"), (4.3, "alcohol", "alcohols", "butan-1-ol"), (2.2, "alkane", "alkanes", "butane")):
        c.circle((10.15, y), 0.1, n=28, fill=FAMILY[k], color=None)
        c.text((10.4, y), STRUT + name, color=FAMILY[k], pos="right", gap=0)
        skeleton(c, record(file), (11.6, y - 0.85), bond=0.62)

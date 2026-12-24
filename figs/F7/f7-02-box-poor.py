"""F7, Chapter 2, fig:knd-poor. Three molecules without an axis, with the element that each of them has."""

import numpy as np
from _f7 import page
from _f7_02 import box_name, only_centre, read, show

from chb.figlib import FULL, figure
from chb.molecule import solid


@figure("f7-02-box-poor", size=(FULL, 2.4), kind="molecule-3d",
        alt="Three molecules side by side. A carbon atom with one hydrogen, one fluorine, one chlorine and one bromine atom has nothing drawn in: the box C1, 1 move. Methanol has an orange plane through carbon, oxygen and two hydrogen atoms: the box Cs, 2 moves. A chain of two carbon atoms with equal atoms opposite has a purple ring in the middle: the box Ci, 2 moves.")
def three(c):
    page(c, FULL, 2.4)
    columns = [("nothing", "C1", "1 move"), ("one mirror", "Cs", "2 moves"), ("a centre", "Ci", "2 moves")]
    xs = [2.2, 6.73, 11.25]
    for x, (head, name, count) in zip(xs, columns, strict=True):
        c.text((x, 5.7), head)
        c.label((x - 0.75, 0.4), box_name(name), pos="center")
        c.text((x + 0.4, 0.4), count, size="footnotesize")
    for x in (4.45, 9.0):
        c.segment((x, 0.2), (x, 5.9), color="light", width=0.7)
    show(c, read("bromochlorofluoromethane"), (30, 14, 0.82, (xs[0], 3.0)))
    methanol = read("methanol")
    x = methanol[1][:, 0]
    assert np.sum(np.abs(x) < 0.02) == 4 and abs(x.sum()) < 1e-6                 # C, O and two H on the mirror, two H exchanged
    show(c, methanol, (58, 14, 0.95, (xs[1], 3.0)), [("p", (1, 0, 0), 1.75)])
    chain = only_centre()
    show(c, chain, (24, 14, 0.78, (xs[2], 3.0)), [("i", 1.75, chain[1][3] / np.linalg.norm(chain[1][3]))])
    assert solid(chain[0]) and np.allclose(chain[1][2:5], -chain[1][5:8])

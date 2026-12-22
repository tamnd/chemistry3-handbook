"""P2, Chapter 1, fig:eqp-ethanol-3d. One molecule of ethanol, and the atoms that its formula counts. Turns on the web."""

import os

from chb.figlib import WIDE, figure
from chb.figlib import chem as ch
from chb.figlib import models, molecules
from chb.figlib import elements as el

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..")
ETHANOL = molecules.structure(os.path.join(ROOT, "structures", "ethanol.yaml"))
ALT = ("One molecule of ethanol as balls and sticks: two carbon atoms and one oxygen atom in a chain, three hydrogen "
       "atoms on the first carbon, two on the second and one on the oxygen. Beside it the atoms sorted: 2 C, 6 H, 1 O.")
COUNT = {"C": 2, "H": 6, "O": 1}


@figure("p2-01-ethanol-3d", size=(WIDE, 1.5), alt=ALT, kind="molecule-3d")
def ethanol_3d(c):
    assert dict(ch.atoms_of("C2H5OH")) == COUNT
    models.molecule(c, ETHANOL, turn=45, tilt=25, scale=0.82)
    for i, (e, n) in enumerate(COUNT.items()):
        y = 0.75 - 0.7 * i
        c.label((4.2, y), f"{n}\\;\\mathrm{{{e}}}", pos="left", gap=0)
        for k in range(n):
            el.atom(c, (4.7 + 0.55 * k, y), e, r=0.22, show="mark")

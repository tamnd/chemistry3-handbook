"""P1, Chapter 2, fig:mol-glucose. One molecule of glucose, a ring. The still twin of interactive/glucose-turn."""

from _p1_02 import structure

from chb.figlib import WIDE, figure
from chb.figlib import chem as ch
from chb.figlib import models


@figure("p1-02-glucose", size=(WIDE, 2.1), kind="molecule-3d",
        alt="One molecule of glucose as balls and sticks. Five carbon atoms and one oxygen atom make a ring. The sixth "
            "carbon atom stands outside. Five more oxygen atoms and twelve hydrogen atoms are around the ring.")
def glucose(c):
    assert dict(ch.atoms_of("C6H12O6")) == {"C": 6, "H": 12, "O": 6}
    models.molecule(c, structure("beta-d-glucose"), turn=20, tilt=35, scale=0.92)

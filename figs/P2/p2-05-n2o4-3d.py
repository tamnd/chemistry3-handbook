"""P2, Chapter 5, fig:far-n2o4-3d. N2O4 and the two NO2 that it opens into. The moving figure is interactive/n2o4-3d."""

import numpy as np

from chb.figlib import WIDE, figure, models, molecules

PAIR = molecules.structure("structures/dinitrogen-tetroxide.yaml")
ONE = molecules.structure("structures/nitrogen-dioxide.yaml")
N = np.array([[0, 0, 0], [-1.7820, 0, 0]])              # the two nitrogen atoms, as in the record
O = np.array([[0.4516, 1.1010, 0], [0.4516, -1.1010, 0]])
P = np.array([[1.0989, 0.4653, 0], [-1.0989, 0.4653, 0]])                                     # the oxygen atoms of NO2


def angle(u, v):
    return float(np.degrees(np.arccos(u @ v / np.linalg.norm(u) / np.linalg.norm(v))))


assert round(float(np.linalg.norm(N[0] - N[1])) * 100) == 178
assert [round(100 * float(np.linalg.norm(v))) for v in (O[0], P[0])] == [119, 119]
assert [round(angle(*v)) for v in (O, P)] == [135, 134]


@figure("p2-05-n2o4-3d", size=(WIDE, 1.9), kind="molecule-3d",
        alt="Balls and sticks. Left: N2O4, two nitrogen atoms with two oxygen atoms each, all six in one plane, with a long bond "
            "between the nitrogen atoms. Right: two bent molecules NO2 apart from each other.")
def n2o4_3d(c):
    models.molecule(c, PAIR, turn=15, tilt=35, scale=0.82, at=(0, 0))
    models.molecule(c, ONE, turn=-25, tilt=25, scale=0.82, at=(5.0, 0))
    models.molecule(c, ONE, turn=30, tilt=25, scale=0.82, at=(7.5, 0))
    c.arrow((2.3, 0.12), (3.4, 0.12), color="accent")
    c.arrow((3.4, -0.12), (2.3, -0.12), color="#C2681C")
    c.label((0, -1.5), r"\mathrm{N_2O_4}", pos="below")
    c.label((6.25, -1.5), r"2\,\mathrm{NO_2}", pos="below")

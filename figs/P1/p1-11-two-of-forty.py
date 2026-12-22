"""P1, Chapter 11, fig:sha-two-of-forty. Bromine pentafluoride and dinitrogen monoxide with their measured shapes, for the example."""

import numpy as np

from chb.figlib import WIDE, domains, figure, models, molecules

BRF5 = molecules.structure("structures/bromine-pentafluoride.yaml")
N2O = molecules.structure("structures/dinitrogen-monoxide.yaml")
assert round(domains.angle(BRF5, 1, 2, 3), 1) == 84.8 and round(domains.angle(N2O, 1, 2, 3)) == 180


@figure("p1-11-two-of-forty", size=(WIDE, 2.35), panels=2, share=False, kind="molecule-3d",
        alt="Left bromine pentafluoride: one F at the top of a pyramid, four F at the corners of its square base and a lone pair below the "
            "bromine. The angle between the top F and a F of the base is 84.8 degrees. "
            "Right dinitrogen monoxide: N, N and O on one straight line, with N at one end and O at the other, and 180 degrees between the bonds.")
def two_of_forty(a, b):
    xyz = np.array(models.mo.solid(BRF5)[1])
    d = np.array([(p - xyz[1]) / np.linalg.norm(p - xyz[1]) for p in np.delete(xyz, 1, axis=0)])
    d *= np.array([-1, -1, 1])                              # half a turn: the single F stands on top, and the lone pair is below
    assert d[0][1] > 0.99 and all(0 < v[1] < 0.15 for v in d[1:])
    domains.groups(a, 6, 1, centre="Br", ends="F", places=np.array([*d, [0, -1, 0]]), turn=28, tilt=24, scale=0.9, angles=[(1, 4, "84.8^\\circ")])
    a.caption = "bromine pentafluoride"
    domains.molecule(b, N2O, 0, 10, scale=1.0)
    b.text((0, 0.5), "180°", pos="above")
    b.caption = "dinitrogen monoxide"

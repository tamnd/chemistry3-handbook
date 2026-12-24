"""F7, Chapter 3, fig:fbd-error-bonds. Tetrafluoromethane with four bond arrows, and their sum in two steps."""

import numpy as np
from _f7_02 import read
from _f7_03 import RED, cross, dart, hook, page, shown, spin

from chb.figlib import FULL, figure


@figure("f7-03-error-bond-dipoles-so-dipole", size=(FULL, 2.8), kind="molecule-3d",
        alt="Left the molecule CF4 with a red arrow in line with each bond, drawn outside the fluorine atom and pointing to the carbon atom, and the words four arrows, with the wrong conclusion a large sum and a red cross. Right the same molecule with two long arrows: the sum of the first two bond arrows points to the left, the sum of the other two to the right, and both have the same length. The sum of all is zero, with a green hook.")
def error(c):
    page(c, FULL, 2.8)
    mol, xyz = read("tetrafluoromethane")
    hub = next(k for k in range(5) if np.linalg.norm(xyz[k]) < 0.2)
    ends = [k for k in range(5) if k != hub]
    xyz = xyz - xyz[hub]
    pair = xyz[ends[0]] + xyz[ends[1]]                                       # turn it so that two bonds open to the right and two to the left
    a = pair / np.linalg.norm(pair)
    b = xyz[ends[0]] - xyz[ends[1]]
    b = b / np.linalg.norm(b)
    xyz = xyz @ np.array([a, b, np.cross(a, b)]).T
    xyz = xyz @ spin(0).T
    one, two = xyz[ends[0]] + xyz[ends[1]], xyz[ends[2]] + xyz[ends[3]]
    assert np.allclose(one, -two, atol=1e-3) and np.allclose(one[1:], 0, atol=1e-3)
    v = (14, 20, 0.95, (3.2, 4.3))
    more = []
    for k in ends:
        p = xyz[k]
        more += dart(c, v, 2.05 * p, 1.42 * p, RED, 2.2, 0.3)
    shown(c, (mol, xyz), v, more)
    c.text((3.2, 1.05), "four polar bonds,")
    c.text((3.2, 0.5), "so a large arrow")
    cross(c, (5.3, 0.78), 0.2)
    c.segment((6.73, 0.4), (6.73, 6.8), color="light", width=0.8)
    v = (14, 20, 0.95, (10.0, 4.3))
    shown(c, (mol, xyz), v)
    for way in (one, two):
        d = way / np.linalg.norm(way)
        for part in dart(c, v, 1.05 * d, 2.75 * d, RED, 3.2):
            part[1]()
    c.text((10.0, 1.05), "two to the left, two to the right:")
    c.label((9.7, 0.5), r"\text{sum} = 0", pos="center")
    hook(c, (11.2, 0.5), 0.2)

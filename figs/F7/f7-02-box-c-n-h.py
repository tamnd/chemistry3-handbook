"""F7, Chapter 2, fig:knd-c-n-h. The dichloroethene with the chlorine atoms on opposite sides: axis, mirror across it and centre."""

import numpy as np
from _f7 import INVERSION, MIRROR, TURN, page
from _f7_02 import Z, read, show

from chb.figlib import WIDE, figure


@figure("f7-02-box-c-n-h", size=(WIDE, 2.3), kind="molecule-3d",
        alt="A flat molecule lies in an orange plane: two carbon atoms with a double bond, and at each of them one hydrogen and one chlorine atom, the chlorine atoms on opposite sides. A blue half-turn axis stands on the plane in the middle of the bond. A purple ring in the middle marks the centre.")
def flat(c):
    page(c, WIDE, 2.3)
    model = read("e-1-2-dichloroethene", Z)
    assert np.allclose(model[1][:, 1], 0, atol=0.01) and all(min(np.linalg.norm(model[1] + p, axis=1)) < 0.02 for p in model[1])
    at = (4.4, 2.8)
    show(c, model, (22, 26, 0.92, at), [("a", (0, 1, 0), 2, 1.9), ("p", (0, 1, 0), 2.35), ("i", 0.01, (0, 1, 0))])
    for y, words, color in ((4.6, r"C_2", TURN), (3.9, r"\sigma_\mathrm{h}", MIRROR), (3.2, "i", INVERSION)):
        c.label((8.2, y), words, pos="center", color=color, size="large")
    c.label((9.3, 3.9), r"\mathrm{C_{2h}}", pos="center", size="large")
    c.segment((8.65, 3.0), (8.65, 4.8), color="muted", width=0.9)

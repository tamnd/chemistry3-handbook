"""P1, Chapter 9, fig:bon-ionic-share. The share of a whole charge from the dipole moment, against the electronegativities."""

import numpy as np
from _p1_09 import CHI_2, MARK, SHARE

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

def gap(name):
    """The difference of the two electronegativities on the scale of Tantardini and Oganov."""
    b = next(x for x in ("Cl", "Br", "F", "I", "O") if name.endswith(x))
    return abs(CHI_2[name[: -len(b)]] - CHI_2[b])


SIDE = {"HF": "left", "HCl": "right", "HBr": "left", "HI": "left", "CO": "right", "NaCl": "left", "LiF": "below", "CsF": "below", "LiI": "right", "KF": "right", "NaF": "above",
        "AgCl": "above", "TlF": "right", "TlCl": "below"}
CROWD = {"LiCl", "LiBr", "KCl", "KBr", "CsCl"}           # points with no name
assert set(SIDE) | CROWD == set(SHARE)


@figure("p1-09-ionic-share", size=(FULL, 2.7), kind="graph",
        alt="A graph with 19 molecules as points. To the right, the difference of the electronegativities from 0 to 2. Up, "
            "the share of a whole charge from 0 to 100 percent. Hydrogen iodide, bromide and chloride lie at 6, 12 and "
            "18 percent, hydrogen fluoride at 41, lithium iodide at 65, sodium chloride at 79 and lithium fluoride at "
            "84. Three molecules with heavier metals lie elsewhere: silver chloride at 52, thallium fluoride at 42 and "
            "thallium chloride at 37. The points climb without a step and stay below 100. Carbon monoxide lies at 2.")
def ionic_share(c):
    c.aspect = "auto"
    assert len(SHARE) == 19
    f = ph.Frame(c, (0, 2.2), (0, 100))
    f.axes("\\Delta\\chi", "", "", "", xticks=(0, 0.5, 1.0, 1.5, 2.0), yticks=(0, 25, 50, 75, 100), grid=True, over=(0.05, 5))
    c.path([f(0, 100), f(2.2, 100)], color="muted", width=0.8, dash="dashed")
    c.text(f(0.55, 89), "share of one whole charge, in percent")
    for name in SHARE:
        p = np.array(f(gap(name), SHARE[name]))
        c.point(p, r=2.1, color="ink" if name != "CO" else MARK)
        if name in SIDE:
            c.label(p, f"\\mathrm{{{name}}}", pos=SIDE[name], gap=3, size="footnotesize")

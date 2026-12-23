"""A1, Chapter 5, fig:abt-indicator. The two forms of phenolphthalein, from their structure records."""

import numpy as np
from _a1_05 import STRUT, page

from chb.figlib import FULL, figure, molecules

COLOURS = "real"
NONE, PINK = molecules.structure("structures/phenolphthalein.yaml"), molecules.structure("structures/phenolphthalein-dianion.yaml")


def put(c, mol, middle, bond):
    xy = np.array(mol.xy)
    centre = (xy.min(axis=0) + xy.max(axis=0)) / 2
    molecules.skeletal(c, mol, at=np.array(middle) - bond * (centre - xy[0]), bond=bond)


@figure("a1-05-indicator-is-an-acid", size=(FULL, 2.95), aspect="auto", kind="structure",
        alt="Left the colourless form of phenolphthalein: one carbon atom with four single bonds holds two phenol rings and a ring of five atoms. Right, on a pink field, the ion after the loss of two protons: "
            "the ring of five atoms is open, and one six-membered ring has a double bond to the central carbon.")
def forms(c):
    page(c, FULL, 2.95)
    c.rounded_rect(0.1, 1.0, 5.75, 7.0, 0.15, color="#9AA3AF", width=0.8)
    c.rounded_rect(7.7, 1.0, 13.36, 7.0, 0.15, color="#9AA3AF", width=0.8, fill="#FBE3EF")
    put(c, NONE, (2.92, 4.0), 0.8)
    put(c, PINK, (10.53, 4.0), 0.8)
    c.arrow((5.95, 4.2), (7.5, 4.2), width=1.2)
    c.arrow((7.5, 3.8), (5.95, 3.8), width=1.2)
    c.text((6.72, 4.65), STRUT + "two protons")
    c.text((6.72, 5.1), STRUT + "minus")
    c.text((2.92, 0.5), STRUT + "colourless, in acid")
    c.text((10.53, 0.5), STRUT + "pink, in base")

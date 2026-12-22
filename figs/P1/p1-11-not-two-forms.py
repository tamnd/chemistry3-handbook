"""P1, Chapter 11, fig:sha-not-two-forms. Two flat drawings of dichloromethane, and one molecule from two sides."""

import numpy as np

from chb.figlib import FULL, elements, figure, models, molecules

MOL = molecules.structure("structures/dichloromethane.yaml")
BOTH = {"Cl beside Cl": [("Cl", 225), ("Cl", 315), ("H", 45), ("H", 135)],
        "Cl across from Cl": [("Cl", 0), ("Cl", 180), ("H", 90), ("H", 270)]}


def cross(c, ends, at):
    """A flat drawing with four bonds at right angles."""
    at = np.asarray(at, float)
    for symbol, deg in ends:
        u = np.array([np.cos(np.radians(deg)), np.sin(np.radians(deg))])
        c.segment(at + 0.24 * u, at + 0.72 * u, width=0.9)
        c.label(at + 0.98 * u, f"\\mathrm{{{symbol}}}", pos="center", color=elements.word_colour(symbol))
    c.label(at, r"\mathrm{C}", pos="center")


@figure("p1-11-not-two-forms", size=(FULL, 1.75), panels=4, share=False, kind="structure",
        alt="Two flat drawings of dichloromethane. In one the two Cl are next to each other, in the other they are "
            "across from each other. Beside each drawing the same model of the molecule, once seen from the front and "
            "once from above. Each view of it looks like one of the drawings.")
def not_two_forms(a, b, c, d):
    for flat, model, (words, ends), (turn, tilt) in zip((a, c), (b, d), BOTH.items(), ((42, 8), (0, 80)), strict=True):
        flat.fixed = 1.0
        cross(flat, ends, (0, 0))
        flat.caption = words
        models.molecule(model, MOL, turn=turn, tilt=tilt, scale=0.72)
    b.caption = "seen from the front"
    d.caption = "seen from above"

"""O1, Chapter 1, fig:car-oil-air. Oil with oxygen on a shelf, a hill, and carbon dioxide with water in the valley."""

import numpy as np
from _o1_01 import CENTRE, OUT, STRUT, WRONG, page

from chb.figlib import FULL, figure, tint

COLOURS = "real"


def way(x):
    """The height of the path in centimetres: a shelf, a hill and a valley."""
    shelf, top, low = 3.0, 4.75, 1.15
    if x < 4.6:
        return shelf
    if x < 6.3:
        return shelf + (top - shelf) * (1 - np.cos(np.pi * (x - 4.6) / 1.7)) / 2
    if x < 9.0:
        return low + (top - low) * (1 + np.cos(np.pi * (x - 6.3) / 2.7)) / 2
    return low


@figure("o1-01-oil-and-air", size=(FULL, 2.25), aspect="auto", kind="energy-profile",
        alt="A path over a hill, drawn and not measured. At the left a bottle of oil stands on a high shelf in the air. Then the path rises to the top of a "
            "hill. Then it goes down to a valley far under the shelf, with carbon dioxide and water. One arrow shows how high the hill is over the shelf, "
            "another how low the valley is under the shelf.")
def oil(c):
    page(c, FULL, 2.25)
    xs = np.linspace(0.6, 13.2, 240)
    pts = [(x, way(x)) for x in xs]
    c.polygon([*pts, (13.2, 0.55), (0.6, 0.55)], fill="#EEF2F1", color=None)
    c.path(pts, color=CENTRE, width=1.8)
    c.arrow((0.35, 0.55), (0.35, 5.3), color="muted", width=0.9)
    c.text((0.55, 5.35), STRUT + "energy", pos="right", gap=0, color="mutedtext")
    x, y = 1.75, 3.03
    c.rounded_rect(x - 0.3, y, x + 0.3, y + 1.0, 0.1, fill="#DCC24A", color="ink", width=0.9)
    c.polygon([(x - 0.12, y + 1.0), (x + 0.12, y + 1.0), (x + 0.1, y + 1.45), (x - 0.1, y + 1.45)], fill="#F2E7B0", color="ink", width=0.9)
    c.polygon([(x - 0.12, y + 1.45), (x + 0.12, y + 1.45), (x + 0.12, y + 1.62), (x - 0.12, y + 1.62)], fill="#A16207", color="ink", width=0.8)
    c.text((3.15, 3.55), STRUT + "oil and oxygen")
    c.text((11.2, 1.62), r"$\mathrm{CO_2}$ and $\mathrm{H_2O}$")
    c.segment((4.6, 3.0), (11.9, 3.0), color="muted", width=0.7, dash="dashed")
    c.arrow((6.3, 3.02), (6.3, 4.68), color=WRONG, width=1.2, both=True)
    c.text((7.35, 5.1), STRUT + "How high is the hill?", pos="right", gap=0, color=WRONG)
    c.arrow((9.3, 2.98), (9.3, 1.2), color=OUT, width=1.2, both=True)
    c.text((9.5, 2.45), STRUT + "How low is the valley?", pos="right", gap=0, color=OUT)
    c.text((13.2, 0.25), STRUT + "drawn, not measured", pos="left", gap=0, color="mutedtext")
    c.text((6.9, 0.25), STRUT + "progress of the reaction", color="mutedtext")
    assert tint(CENTRE, 0.5)

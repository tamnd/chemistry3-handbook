"""F4, Chapter 7, fig:arr-backward. The open double arrow asks for the bottles, and a plain arrow comes back from them."""

import numpy as np
from _f4_arrows import arrow
from _f4_tags import page

from chb.figlib import FULL, figure, molecules
from chb.molecule import molecule

H = 2.15
ESTER = {"id": "ethyl-ethanoate", "name": "ethyl ethanoate", "formula": "C4H8O2", "charge": 0, "smiles": "CC(=O)OCC",
         "layout": {"by": "by hand", "xy": [[0, 0], [0.866, 0.5], [0.866, 1.5], [1.732, 0], [2.598, 0.5], [3.464, 0]]}}


@figure("f4-07-backward-question", size=(FULL, H), aspect="auto", kind="structure",
        alt="Left: the molecule ethyl acetate, with the bond between the carbon atom of C=O and the next oxygen atom cut by a wavy "
            "line. An open double arrow leads to two bottles on a shelf, acetic acid and ethanol. Below, a plain arrow leads back "
            "from the bottles to the ester.")
def backward_question(c):
    page(c, FULL, H)
    d = molecules._place(c, 0.4, 3.35, lambda cc, p: molecules.skeletal(cc, molecule(ESTER), p, bond=0.85))
    a, b = d.atom(2), d.atom(4)
    m = (a + b) / 2
    u = (b - a) / ((b - a) ** 2).sum() ** 0.5
    n = np.array([-u[1], u[0]])
    t = np.linspace(-1, 1, 60)
    wave = [m + 0.42 * k * n + 0.06 * np.sin(8 * k) * u for k in t]
    c.path(wave, color="accent", width=1.1)
    c.text((1.9, 1.95), "ethyl acetate", pos="center")
    arrow(c, "backward", (4.5, 3.35), 1.9, "accent", 1.0)
    c.text((5.45, 3.85), "from what?", pos="center", color="accent")
    c.segment((7.1, 1.65), (13.1, 1.65), width=1.6)
    for x, name, words in ((8.55, "ethanoic-acid", "acetic acid"), (11.65, "ethanol", "ethanol")):
        w, h, neck = 1.25, 2.55, 0.32
        y = 1.65
        c.path([(x - neck, y + h + 0.45), (x - neck, y + h), (x - w, y + h - 0.45), (x - w, y), (x + w, y), (x + w, y + h - 0.45),
                (x + neck, y + h), (x + neck, y + h + 0.45)], color="muted", width=1.0)
        c.rounded_rect(x - neck - 0.06, y + h + 0.45, x + neck + 0.06, y + h + 0.68, 0.03, fill="muted", color=None)
        mol = molecules.structure(f"structures/{name}.yaml")
        t = molecules._place(c, x - 0.96, y + 1.32, lambda cc, p, mol=mol: molecules.skeletal(cc, mol, p, bond=0.62))
        assert x - w < t.box[0] and t.box[2] < x + w
        c.text((x, y + 0.36), words, pos="center")
    c.path([(12.9, 0.85), (0.6, 0.85)], color="ink", width=0.8, arrow="->")
    c.text((6.75, 0.45), "the reaction, later in the laboratory: mix, warm, add a helper", pos="center", color="muted")

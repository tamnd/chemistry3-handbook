"""O1, Chapter 3, fig:whe-three-views. Vinegar on the paper, its molecules and ions in water, and the acid beside its anion."""

import numpy as np
from _o1_03 import both, molecules, put, tint, words

from chb import molecule as mo
from chb.figlib import FULL, figure, models, style
from chb.figlib import chem as ch

COLOURS = "real"
W, H = 4.1, 5.0
ACID, ION = molecules.structure("structures/acetic-acid.yaml"), molecules.structure("structures/ethanoate.yaml")
PLAIN = molecules.structure("structures/ethanoic-acid.yaml")
WATER, OXONIUM = molecules.structure("structures/water.yaml"), molecules.structure("structures/oxonium.yaml")
PLACES = np.array(mo.solid(ACID)[1])
ch.conserved({"CH3COOH": 1, "H2O": 1}, {"CH3COO-": 1, "H3O+": 1})


@figure("o1-03-three-views-vinegar", size=(FULL, 2.55), panels=3, kind="three-views",
        alt="Three views of vinegar. What you see: a strip of yellow paper with a red wet end. What the particles do: two molecules of ethanoic acid, one "
            "ethanoate ion with a minus sign and one ion H3O with a plus sign among molecules of water. What the symbols say: the Lewis structure of "
            "ethanoic acid above, and below it the ethanoate ion with three lone pairs and a minus on one oxygen.")
def three_views(see, do, symbols):
    ch.three_views(see, do, symbols, frame=False)
    for c in (see, do, symbols):
        c.view(0, W, 0, H)
        c.path([(0, 0), (W, 0), (W, H), (0, H)], color="light", width=style.AXIS, closed=True, layer=0)
    see.rounded_rect(1.55, 0.9, 2.55, 4.6, 0.06, fill=tint("#E9C46A", 0.35), color="muted", width=0.8)
    see.rounded_rect(1.55, 0.9, 2.55, 2.4, 0.06, fill="#D1495B", color="muted", width=0.8)
    words(see, W / 2, 0.42, "wet with vinegar", "mutedtext")
    s = 0.3
    models.molecule(do, ACID, 10, 10, s, (1.05, 4.15))
    models.molecule(do, ACID, 190, 20, s, (2.95, 1.45))
    models.molecule(do, ION, 100, 15, s, (3.0, 3.55), xyz=PLACES[:7])
    words(do, 3.72, 4.15, "$-$")
    models.molecule(do, OXONIUM, 20, 30, s, (1.05, 1.5))
    words(do, 1.55, 1.85, "$+$")
    for x, y, turn, tilt in ((2.05, 4.5, 80, 40), (0.6, 2.85, 0, 10), (1.75, 2.75, 200, 20), (2.1, 0.95, 120, 30), (3.65, 2.45, 260, 20)):
        models.molecule(do, WATER, turn, tilt, s, (x, y))
    words(do, W / 2, 0.42, "molecules and ions", "mutedtext")
    a = put(symbols, lambda cc, p: molecules.lewis(cc, PLAIN, p, bond=0.82, h=[4]), 0.65, 3.8)
    symbols.path([(1.3, 2.75), (1.3, 2.05)], width=0.8, arrow="->")
    words(symbols, 1.5, 2.4, r"without $\mathrm{H^+}$", "ink", "right")
    put(symbols, lambda cc, p: molecules.lewis(cc, ION, p, bond=0.82, h=[]), a.box[0], 1.4)
    words(symbols, W / 2, 0.42, "acid and anion", "mutedtext")

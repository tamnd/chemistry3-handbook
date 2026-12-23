"""O1, Chapter 5, fig:trn-three-views. Butane as a liquid in a lighter, as molecules of many shapes, and as one circle that turns."""

import numpy as np
from _o1_05 import BUTANE, STRUT, chain, circle, lighter, turn_arrow

from chb.figlib import FULL, figure, models, molecules, style
from chb.figlib import chem as ch

COLOURS = "real"
W, H = 4.36, 4.9


@figure("o1-05-three-views-butane", size=(FULL, 2.45), panels=3, kind="three-views",
        alt="Three views of butane. What you see: a lighter with a clear liquid. What the particles do: five molecules of butane, "
            "some stretched and some bent. What the symbols say: the formula CH3CH2CH2CH3 and a circle for the middle bond, with "
            "an arrow that turns the back half and the letter phi for the turn angle.")
def three_views_butane(see, do, symbols):
    ch.three_views(see, do, symbols, frame=False)
    for c in (see, do, symbols):
        c.view(0, W, 0, H)
        c.path([(0, 0), (W, 0), (W, H), (0, H)], color="light", width=style.AXIS, closed=True, layer=0)
    lighter(see, 1.35, 0.95, 0.72)
    see.text((W / 2, 0.42), STRUT + "a clear liquid", color="mutedtext")
    mol = molecules.structure("structures/butane.yaml")
    for turn, x, y, a, b in ((180, 1.2, 4.0, 10, 20), (60, 3.25, 3.9, -30, 10), (180, 2.2, 2.85, 25, -15), (-60, 1.05, 1.75, 20, 25),
                             (180, 3.25, 1.7, -20, 10)):
        xyz = chain([float(turn)])
        models.molecule(do, mol, a, b, 0.3, (x, y), xyz=xyz - xyz[:4].mean(0))
    do.fixed = 0
    do.text((W / 2, 0.42), STRUT + "chains that turn", color="mutedtext")
    symbols.label((W / 2, 4.35), r"\mathrm{CH_3CH_2CH_2CH_3}", pos="center")
    o = np.array([W / 2 - 0.05, 2.45])
    circle(symbols, o, *BUTANE, 60)
    turn_arrow(symbols, o, 0.62, 5, 55)
    symbols.label((o[0] + 0.66, o[1] + 0.98), r"\varphi", pos="center", color="accent")
    symbols.text((W / 2, 0.42), STRUT + "a circle and its angle", color="mutedtext")

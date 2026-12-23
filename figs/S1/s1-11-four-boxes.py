"""S1, Chapter 11, fig:new-four-boxes. Four boxes with a sign, what can come next from each one, and a bin for the rest."""

import numpy as np
from _s1 import CM, MATERIALS, Art, box, ground, page, thing, tube
from _s1_11 import XS, arrow, can, carton, front, old

from chb.figlib import FULL, figure

COLOURS = "real"
IN = {"paper": (("news", -0.45, 0.76, 4), ("tube", 0.45, 0.84, -8)), "glass": (("glass jar", -0.45, 0.72, 0), ("glass bottle", 0.45, 0.8, 0)), "metal": (("steel", -0.42, 0.68, 0), ("aluminium", 0.48, 0.62, 0)),
      "plastic": (("plastic bottle", -0.45, 0.8, 0), ("pot", 0.45, 0.8, 0)), "rest": (("boot", 0.0, 0.78, 0),)}


@figure("s1-11-four-boxes", size=(FULL, 3.5), kind="drawing",
        alt="Four boxes with a sign. Paper: under it, after an arrow, a new box of card. Glass: a new jar. Metal: a new can. Plastic: a red watering can. On the right a grey "
            "bin for the rest with an old rubber boot in it. No arrow goes from the bin.")
def four_boxes(c):
    page(c, FULL, 3.5)
    a = ground(c, 0.05, 0.05, 13.4, CM * 3.5 - 0.05)
    for kind, x in XS.items():
        for name, dx, s, t in IN[kind]:
            old(Art(c, (x + dx, 5.55), s, turn=t), name)
        front(Art(c, (x, 4.2)), kind)
        a.word((x, 8.3), kind)
        if kind != "rest":
            arrow(a, [(x, 4.0), (x, 2.95)])
            a.shape(box(x - 1.2, 0.25, x + 1.2, 2.8, 0.2), "#FFFFFF", "#C9B99C", 1.2)
    carton(Art(c, (XS["paper"], 0.6), 0.72))
    thing(Art(c, (XS["glass"], 0.5), 1.0), "jar", "glass")
    can(Art(c, (XS["metal"], 0.55), 0.78), "aluminium", sign=False)
    b = Art(c, (XS["plastic"] - 0.05, 0.75), 0.82)
    b.made(tube([(0.5, 0.3), (1.0, 0.7), (1.3, 1.35)], 0.24), "plastic")
    b.stroke([(-0.6, 1.2), (-1.15, 1.1), (-1.1, 0.45), (-0.6, 0.3)], MATERIALS["plastic"][1], 2.8)
    b.made(np.array([(-0.65, 0.02), (0.65, 0.02), (0.55, 1.25), (-0.55, 1.25)]), "plastic")

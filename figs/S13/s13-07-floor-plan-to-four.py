"""S13, Chapter 7, fig:roo-floor-plan-to-four. The subshells 1s to 4p over each other in the order of filling, with their rooms."""

from _s13 import page
from _s13_07 import SUB, flat

from chb.figlib import FULL, boxes, figure

NAMES = {2: "helium", 4: "beryllium", 10: "neon", 12: "magnesium", 18: "argon", 20: "calcium", 30: "zinc", 36: "krypton"}
ORDER = ("1s", "2s", "2p", "3s", "3p", "4s", "3d", "4p")


@figure("s13-07-floor-plan-to-four", size=(FULL, 3.1), kind="energy-profile",
        alt="Eight steps from below: 1s, 2s, 2p, 3s, 3p, 4s, 3d, 4p. The s steps have one box, the p steps three, the 3d step five. An arrow at the "
            "left goes up, for more energy. At the right the count of electrons up to each step: 2, 4, 10, 12, 18, 20, 30, 36, with the element that is "
            "reached: helium, beryllium, neon, magnesium, argon, calcium, zinc, krypton.")
def plan(c):
    page(c, FULL, 3.1)
    step, y0, side = 0.84, 0.35, 0.56
    c.arrow((0.75, y0), (0.75, y0 + 8 * step + 0.15), color="ink", width=1.0)
    c.text((0.3, y0 + 8 * step + 0.42), "energy", pos="right")
    x = {"s": 1.95, "p": 3.75, "d": 6.65}
    total = 0
    for k, name in enumerate(ORDER):
        y = y0 + k * step
        total += 2 * boxes.places(name)
        flat(c, x[name[1]], y, name, side=side, below=False)
        end = x[name[1]] + side * boxes.places(name)
        c.segment((end + 0.15, y + side / 2), (10.15, y + side / 2), color="muted", width=0.5, dash="dotted")
        c.label((10.75, y + side / 2), str(total), pos="center", color=SUB[name[1]])
        c.text((11.25, y + side / 2), NAMES[total], pos="right")
    top = y0 + 8 * step + 0.12
    c.text((10.25, top), "full with electron number", pos="center", size="footnotesize", color="mutedtext")

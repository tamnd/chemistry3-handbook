"""T1, Chapter 1. The mill for raw sugar on one sheet: nine boxes. The order of the steps is that of the EPA (epasugarcane1997)."""

from _t1 import ENERGY, arrow, page, words
from _t1_mill import HEAT, SMOKE, WAYS, boxes, diamond

from chb.figlib import FULL, figure

H = 3.6
ROAD = (1, 2, 3, 6, 8, 10, 12, 15, 17)
WAY = {4: "mass", 5: "mass", 7: "gone", 9: "gone", 11: "gone", 13: "round", 14: "gone", 16: "gone"}
NUMBER = {1: (0.5, 5.5), 2: (3.0, 5.5), 3: (5.55, 5.5), 4: (6.85, 4.55), 5: (6.85, 6.8), 6: (8.1, 5.5), 7: (9.4, 4.55),
          8: (10.6, 5.5), 9: (12.35, 6.7), 10: (6.0, 3.4), 11: (2.3, 0.8), 12: (4.25, 1.7), 13: (4.45, 2.8), 14: (6.0, 0.8),
          15: (7.55, 1.7), 16: (9.35, 2.5), 17: (10.75, 1.7)}
NAME = {1: (0.1, 6.05, "right", "cane"), 4: (7.1, 4.2, "right", "water"), 5: (6.5, 6.8, "left", ["pressed", "fibre"]),
        6: (8.1, 6.05, "center", "juice"), 7: (9.65, 4.2, "right", "mud"), 8: (10.6, 6.25, "center", ["clear", "juice{}"]),
        9: (12.35, 7.8, "center", "steam"), 10: (11.0, 3.68, "center", "syrup"), 11: (2.6, 0.5, "right", "steam"),
        12: (4.3, 1.1, "center", "grains in syrup"), 13: (4.85, 2.5, "right", "syrup"), 14: (6.3, 0.5, "right", "molasses"),
        15: (7.65, 1.15, "center", "wet sugar"), 16: (9.65, 2.75, "right", "steam"), 17: (11.75, 1.7, "right", ["raw", "sugar"])}


@figure("t1-01-mill-flow-sheet", size=(FULL, H), kind="drawing",
        alt="The flow sheet of a sugar mill with nine boxes. A thick line goes from cane through pile up, cut, press, clean and boil down, then back to the left and through make crystals, spin and dry to raw sugar, stream 17. Water goes into the press. Pressed fibre goes up to the box burn, and a red wavy arrow with heat goes from there to boil down. Steam leaves boil down, make crystals and dry. Mud leaves clean, and molasses leaves spin. A violet arrow with two heads carries syrup from spin back to make crystals.")
def way(c):
    page(c, FULL, H)
    boxes(c)
    for n, pts in WAYS.items():
        arrow(c, pts, WAY.get(n, "mass"), width=2.4 if n in ROAD else 1.1)
        diamond(c, *NUMBER[n], n, r=0.23)
    arrow(c, SMOKE, "gone")
    words(c, 9.5, 8.75, "smoke, ash", pos="right")
    arrow(c, HEAT, "energy")
    words(c, 10.7, 7.98, "heat", colour=ENERGY)
    for x, y, pos, t in NAME.values():
        words(c, x, y, t, pos=pos)

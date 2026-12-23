"""The refrigerator of S2, for Chapters 3, 6 and 7. Copy this file without a change.

One tall white cabinet with two doors. The freezer is on top, behind the blue door with the white crystal, where no child reaches it.
The refrigerator is under it, behind the white door. The two never look alike, because a can comes from the refrigerator and never
from the freezer.

fridge(a, freezer="shut", cold="shut") draws it on the line y = 0, 2.8 units wide and 6.4 high. An open door hangs at the left side.
Put things into the open rooms at SHELF: SHELF["freezer"], SHELF["low"], SHELF["middle"], SHELF["high"] are the heights of the
shelves, and the rooms go from x = -1.15 to 1.15. The rooms are 1.55 and about 1.05 units high.
freezer_cut(a) draws the freezer alone and large, cut open: the room goes from x = -1.7 to 1.7 and from y = 0.3 to 2.9."""

import numpy as np
from _s2 import INK, box

BODY, LINE, DOOR, ROOM, SHEET = "#F4F6F8", "#5B6472", "#FFFFFF", "#E3F1F8", "#A8C4D6"
BLUE = "#6FA6D6"
SHELF = {"freezer": 4.55, "low": 0.45, "middle": 1.65, "high": 2.85}


def crystal(a, p, r, color="#FFFFFF", width=2.0):
    """The sign of the freezer: a crystal with six arms."""
    for k in range(6):
        t = np.radians(60 * k + 30)
        d, n = np.array([np.cos(t), np.sin(t)]), np.array([-np.sin(t), np.cos(t)])
        q = np.asarray(p, float)
        a.stroke([q, q + r * d], color, width, soft=False)
        for s in (-1, 1):
            a.stroke([q + 0.55 * r * d, q + 0.85 * r * d + 0.28 * s * r * n], color, 0.8 * width, soft=False)


def _open_door(a, y0, y1, fill):
    """A door that is open to the left. Its inner side with two small racks shows."""
    a.shape([(-1.4, y0), (-1.4, y1), (-2.75, y1 - 0.22), (-2.75, y0 - 0.22)], fill, LINE, 1.4)
    a.shape([(-1.55, y0 + 0.12), (-1.55, y1 - 0.16), (-2.6, y1 - 0.34), (-2.6, y0 - 0.06)], BODY, LINE, 0.9)


def fridge(a, freezer="shut", cold="shut"):
    """The whole refrigerator, with each door "shut" or "open"."""
    for x in (-1.15, 0.85):
        a.shape(box(x, 0.0, x + 0.3, 0.25, 0.04), LINE, INK, 1.0)
    a.shape(box(-1.4, 0.15, 1.4, 6.4, 0.16), BODY, LINE, 1.6)
    if freezer == "open":
        a.shape(box(-1.2, 4.45, 1.2, 6.2, 0.08), "#CFE6F3", LINE, 1.2)
        a.stroke([(-1.2, SHELF["freezer"]), (1.2, SHELF["freezer"])], SHEET, 2.0, soft=False)
        _open_door(a, 4.4, 6.3, BLUE)
    else:
        a.shape(box(-1.32, 4.38, 1.32, 6.3, 0.12), BLUE, LINE, 1.3)
        crystal(a, (0.1, 5.4), 0.55)
        a.shape(box(-1.12, 4.7, -0.98, 5.5, 0.06), "#D9DEE4", LINE, 1.0)
    if cold == "open":
        a.shape(box(-1.2, 0.33, 1.2, 4.16, 0.08), ROOM, LINE, 1.2)
        for y in ("low", "middle", "high"):
            a.stroke([(-1.2, SHELF[y]), (1.2, SHELF[y])], SHEET, 2.0, soft=False)
        _open_door(a, 0.3, 4.24, DOOR)
    else:
        a.shape(box(-1.32, 0.27, 1.32, 4.25, 0.12), DOOR, LINE, 1.3)
        a.shape(box(-1.12, 2.7, -0.98, 3.9, 0.06), "#D9DEE4", LINE, 1.0)


def freezer_cut(a):
    """The freezer alone, cut open from the front: thick walls and the cold room, with the crystal on its back wall."""
    a.shape(box(-2.05, -0.05, 2.05, 3.25, 0.2), BLUE, LINE, 1.6)
    a.shape(box(-1.88, 0.12, 1.88, 3.08, 0.14), BODY, LINE, 0.9)
    a.shape(box(-1.7, 0.3, 1.7, 2.9, 0.1), "#CFE6F3", LINE, 1.2)
    crystal(a, (1.2, 2.42), 0.32, width=2.0)
    for s in (-1, 1):
        a.shape([(1.68 * s, 0.34), (1.68 * s, 0.72), (1.55 * s, 0.52), (1.3 * s, 0.4), (0.9 * s, 0.34)], "#FFFFFF", "#9FCFE6", 0.8)
    a.stroke([(-1.7, 0.33), (1.7, 0.33)], SHEET, 2.4, soft=False)

"""E1, Chapter 8, fig:lau-capsule. A closed box high up in a cupboard with a lock, out of reach of a child. No capsule is drawn."""

from _e1 import page, tint
from _e1_08 import STRUT

from chb.figlib import FILL, FULL, figure

WOOD = "#92400E"


@figure("e1-08-capsule-is-no-sweet", size=(FULL, 2.7), kind="drawing",
        alt="A wall cupboard with a lock, far above the head of a small child. Dashed lines show a closed box with its label behind the door.")
def cupboard(c):
    page(c, FULL, 2.7)
    c.segment((0.3, 0.35), (13.1, 0.35), width=1.4)
    c.path([(4.6, 3.9), (9.4, 3.9), (9.4, 6.6), (4.6, 6.6)], closed=True, color=WOOD, width=1.4, fill=tint(WOOD, 0.85), layer=FILL)
    c.segment((7.0, 3.9), (7.0, 6.6), color=WOOD, width=1.1)
    c.path([(5.05, 4.2), (6.55, 4.2), (6.55, 5.7), (5.05, 5.7)], closed=True, color="ink", width=1.0, dash="dashed")
    c.segment((5.05, 5.35), (6.55, 5.35), color="ink", width=0.8, dash="dashed")
    c.text((5.8, 4.95), STRUT + "closed")
    c.text((5.8, 4.52), STRUT + "box")
    c.arc((7.0, 5.2), 0.2, 0, 180, color="ink", width=1.6)
    c.path([(6.74, 4.72), (7.26, 4.72), (7.26, 5.2), (6.74, 5.2)], closed=True, color="ink", width=1.0, fill="#D1D5DB")
    c.circle((7.0, 4.97), 0.07, color="ink", fill="ink", width=0.5)
    c.circle((2.2, 2.1), 0.36, width=1.1, fill="white")
    c.path([(2.2, 1.74), (2.2, 1.0)], width=1.1)
    c.path([(1.75, 1.2), (2.2, 1.55), (2.65, 1.2)], width=1.1)
    c.path([(1.9, 0.38), (2.2, 1.0), (2.5, 0.38)], width=1.1)
    c.segment((2.9, 2.46), (12.6, 2.46), color="muted", width=0.7, dash="dotted")
    for x, y, t, pos in ((9.7, 5.6, "high up", "right"), (9.7, 5.15, "a door with a lock", "right"), (9.7, 4.7, "the first box, with its label", "right"), (12.6, 2.1, "height of a small child", "left")):
        c.text((x, y), STRUT + t, pos=pos, gap=0)

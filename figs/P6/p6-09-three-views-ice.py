"""P6, Chapter 9, fig:lef-three-views. An ice cube, its atoms, and arrows on a grid."""

from _p6_09 import (
    FULL,
    GREY,
    SMALL,
    WAY,
    draw_sheet,
    near_atoms,
    page,
    random_sheet,
    tint,
    water_sheet,
    words,
)
from chb.figlib import figure

ICE_BLUE = "#7DB7DC"


@figure("p6-09-three-views-ice", size=(FULL, 2.55), kind="three-views",
        alt="Three views. What you see: an ice cube from the tray. What the atoms do: oxygen atoms on the points of a square net, one "
            "hydrogen atom on each line, near one of its ends. What you count: the same net with one arrow on each line, two in and two "
            "out at each point.")
def f(c):
    page(c, FULL, 2.55)
    for x, a, b in ((2.0, "what you see", "a cube from the tray"), (6.6, "what the atoms do", "drawn flat"),
                    (11.3, "what you count", "two out, two in")):
        words(c, x, 6.1, a)
        words(c, x, 5.68, b, size=SMALL, color=GREY)
    for x in (4.15, 9.05):
        c.segment((x, 0.2), (x, 6.2), color=GREY, width=0.5)
    # the cube: front, top and side, with a cloudy middle of small bubbles
    front, top = [(0.65, 0.9), (2.7, 0.9), (2.7, 3.2), (0.65, 3.2)], [(0.65, 3.2), (2.7, 3.2), (3.45, 4.0), (1.4, 4.0)]
    side = [(2.7, 0.9), (3.45, 1.7), (3.45, 4.0), (2.7, 3.2)]
    for pts, k in ((front, 0.72), (top, 0.86), (side, 0.55)):
        c.path(pts, closed=True, color=ICE_BLUE, fill=tint(ICE_BLUE, k), width=1.4)
    for x, y, r in ((1.5, 2.1, 0.09), (1.75, 1.8, 0.06), (1.95, 2.2, 0.07), (1.65, 2.45, 0.05), (1.4, 1.75, 0.05), (1.9, 1.95, 0.05)):
        c.circle((x, y), r, color=ICE_BLUE, fill="white", width=0.7)
    c.path([(0.85, 2.9), (0.85, 1.9)], color="white", width=2.0)
    right, down = random_sheet(3, 3, 5)
    water_sheet(c, 5.4, 3.95, near_atoms(right, down), 3, 3, 1.2, big=0.2, small=0.12, reach=0.62)
    draw_sheet(c, 10.1, 3.95, right, down, 1.2, color=WAY, width=1.3, pale=False)

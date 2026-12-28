"""Q2, Chapter 3, fig:bas-borrowing. Two workers with few tools, apart and in one room."""
from _q2_03 import FULL, HYBRID, INK, STRUT, WIDE, card, figure, np, page, tint

from chb.figlib import physics as pl


def tool(c, x, y, k, col):
    if k == 0:                                             # a spanner
        c.segment((x, y), (x, y + 0.55), color=col, width=2.2)
        c.arc((x, y + 0.7), 0.15, 130, 410, color=col, width=2.2)
    elif k == 1:                                           # a hammer
        c.segment((x, y), (x, y + 0.7), color=col, width=2.0)
        c.segment((x - 0.2, y + 0.72), (x + 0.2, y + 0.72), color=col, width=4.0)
    elif k == 2:                                           # a screwdriver
        c.segment((x, y), (x, y + 0.4), color=col, width=4.0)
        c.segment((x, y + 0.4), (x, y + 0.85), color=col, width=1.4)
    else:                                                  # a pump
        c.segment((x, y), (x, y + 0.6), color=col, width=3.4)
        c.segment((x, y + 0.6), (x, y + 0.85), color=col, width=1.2)
        c.segment((x - 0.18, y + 0.87), (x + 0.18, y + 0.87), color=col, width=1.8)


def bow(a, b, d):
    """A smooth way from a to d that bends toward b."""
    t = np.linspace(0, 1, 40)[:, None]
    return (1 - t) ** 2 * np.array(a) + 2 * t * (1 - t) * np.array(b) + t ** 2 * np.array(d)


def toolbox(c, x, y, tools, col):
    for i, k in enumerate(tools):
        tool(c, x - 0.3 + 0.6 * i, y + 0.45, k, col)
    c.polygon([(x - 0.7, y), (x + 0.7, y), (x + 0.7, y + 0.6), (x - 0.7, y + 0.6)], color=col, fill=tint(col, 0.75), width=1.1)


@figure("q2-03-borrowing", size=(FULL, 1.95), kind="story",
        alt="Left, two rooms with a wall between them. In each stands one person with a toolbox of two tools, blue tools in one room and orange tools in the other. Right, one room with both persons and both boxes. Arrows lead from each person to the box of the other.")
def borrowing(c):
    page(c, FULL, 1.95)
    for x0, x1 in ((0.05, 3.1), (3.3, 6.35), (7.2, 13.35)):
        card(c, x0, 0.95, x1, 4.85)
    for x, box_x, tools, col in ((0.8, 2.15, (0, 1), HYBRID), (4.05, 5.4, (2, 3), WIDE), (8.0, 9.35, (0, 1), HYBRID), (12.6, 11.2, (2, 3), WIDE)):
        pl.person(c, (x, 1.1), h=2.5, arm=-60, color=INK)
        toolbox(c, box_x, 1.1, tools, col)
    c.path(bow((8.45, 3.3), (9.9, 5.2), (11.1, 2.75)), color=HYBRID, width=1.3, arrow="->")
    c.path(bow((12.15, 3.3), (10.6, 6.0), (9.45, 2.75)), color=WIDE, width=1.3, arrow="->")
    c.text((3.2, 0.4), STRUT + "each alone: slow")
    c.text((10.3, 0.4), STRUT + "in one room: each is faster")

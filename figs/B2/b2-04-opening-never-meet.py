"""B2, Chapter 4, fig:nad-opening. Sugar and oxygen do not meet; a stairway with carriers lies between them."""

from _b2_04 import ELECTRON, GREY, OXYGEN, bend, electron, lines, page, say, tint, tray
from chb.figlib import FULL, figure

H = 2.9


@figure("b2-04-opening-never-meet", size=(FULL, H), kind="drawing",
        alt="At the left a cube of sugar, at the right two molecules of oxygen, each two red balls. A dashed arrow above goes straight from one to "
            "the other through a small flame, with the words outside a cell: one step. Below it a stairway goes down from the sugar to the oxygen. "
            "On each stair stands a carrier with blue dots, and small arrows show the dots going from stair to stair.")
def draw(c):
    page(c, FULL, H)
    for pts, k in (([(0.5, 4.9), (1.6, 4.6), (1.6, 5.8), (0.5, 6.1)], 0.9),
                   ([(1.6, 4.6), (2.4, 5.0), (2.4, 6.2), (1.6, 5.8)], 0.8), ([(0.5, 6.1), (1.6, 5.8), (2.4, 6.2), (1.3, 6.5)], 0.96)):
        c.polygon(pts, fill=tint(GREY, k), color=GREY, width=1.0)
    say(c, 1.45, 6.85, "sugar")
    for x, y in ((11.5, 1.75), (12.4, 2.5)):
        for d in (-0.22, 0.22):
            c.circle((x + d, y + 0.4 * d), 0.28, fill=tint(OXYGEN, 0.35), color=OXYGEN, width=1.1)
    say(c, 12.0, 1.0, "oxygen")
    bend(c, (2.7, 5.9), (12.3, 3.1), 1.05, GREY, 1.1, "dashed")
    fx, fy = 8.0, 5.9
    flame = ((0, 2), (0.45, 1.1), (0.95, 0.35), (0.85, -0.55), (0, -1.05), (-0.85, -0.55), (-0.95, 0.25), (-0.5, 0.6), (-0.35, 1.2), (0, 2))
    c.path([(fx + 0.30 * a, fy + 0.34 * b) for a, b in flame], fill="#FDBA74", color="#EA580C", width=1.0, closed=True)
    lines(c, 8.6, 6.55, ("outside a cell:", "one step and a flame"), "right", "mutedtext")
    steps = [(2.7, 3.9), (4.7, 3.2), (6.7, 2.5), (8.7, 1.8)]
    c.path([(1.2, 3.9), *[q for x, y in steps for q in ((x + 0.0, y), (x + 2.0, y), (x + 2.0, y - 0.7))][0:-1]], color="ink", width=1.6)
    for k, (x, y) in enumerate(steps):
        if k == 0:
            tray(c, x + 0.95, y + 0.42, True, False, 0.36, "")
        elif k == 1:
            tray(c, x + 0.95, y + 0.42, True, True, 0.36, "")
        else:
            c.polygon([(x + 0.95 + 0.42 * u, y + 0.46 + 0.42 * v) for u, v in ((0, 1), (1, 0), (0, -1), (-1, 0))], fill=tint(ELECTRON, 0.86), color=ELECTRON, width=1.3)
            electron(c, x + 0.95, y + 0.46)
        if k < 3:
            bend(c, (x + 1.45, y + 0.75), (x + 2.6, y + 0.1), 0.3, ELECTRON, 1.3)
    bend(c, (10.15, 2.55), (11.05, 1.95), 0.2, ELECTRON, 1.3)
    bend(c, (1.75, 4.5), (3.2, 4.45), 0.3, ELECTRON, 1.3)
    lines(c, 1.2, 2.35, ("inside a cell:", "a stairway, and somebody", "carries the electrons"), "right", "mutedtext")

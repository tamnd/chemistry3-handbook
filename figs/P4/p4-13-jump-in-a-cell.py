"""P4, Chapter 13, fig:jum-jump-in-a-cell. The idea of a temperature jump."""

from _p4_13 import FULL, HIDDEN, LIGHT, PUSH, beam, bulb, cell, detector, frame, math, page, way

from chb.figlib import figure


@figure("p4-13-jump-in-a-cell", size=(FULL, 2.3), kind="apparatus",
        alt="A lamp at the left sends a ray through a small cell with a purple liquid to a detector. Red waves from below stand for a sudden warmth. From the detector an arrow goes to a graph with a curve that "
            "runs to a new level after the jump.")
def jump(c):
    page(c, FULL, 2.3)
    y = 3.4
    bulb(c, 0.85, y, 0.3)
    c.text((0.85, y + 0.95), "light", pos="center", color=LIGHT)
    cell(c, 3.7, y - 1.0, 1.4, 2.3, HIDDEN, 0.7)
    beam(c, (1.55, y), (2.9, y))
    beam(c, (4.5, y), (5.55, y))
    detector(c, 5.65, y, 0.6, 1.1)
    c.text((5.95, y + 0.95), "detector", pos="center")
    for x in (3.3, 3.7, 4.1):
        c.path([*[(x + (0.08 if k % 2 else -0.08), y - 2.05 + 0.1 * k) for k in range(6)], (x, y - 1.47), (x, y - 1.12)], color=PUSH, width=1.5, arrow="->")
    c.text((3.7, y - 2.4), "sudden warmth", pos="center", color=PUSH)
    way(c, (6.35, y), (7.35, y), width=1.2)
    f = frame(c, (-1, 5), (0, 1), (8.0, 1.0, 12.5, 4.8))
    f.axes("t", "\\mathrm{signal}", "", "", xticks=(), yticks=(), over=0.3)
    f.curve(lambda t: 0.2 if t < 0 else 0.8 - 0.6 * math.exp(-t), -1, 5, color=HIDDEN, width=2.2, n=300)
    way(c, tuple(f(0, 0.9)), tuple(f(0, 0.32)), color=PUSH, width=1.6)
    c.text(f(0.15, 0.93), "the jump", pos="right", gap=0, color=PUSH)

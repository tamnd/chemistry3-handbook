"""F2, Chapter 13, fig:was-fridge. An ordinary fridge with a lamp, a switch and a lunch, and a fridge that was built for a laboratory."""

from _f2_01 import HOT
from _f2_13 import WATER
from _f2_13_store import GOOD, SOLVENT, STEEL, bottle, tint, tray, words

from chb.figlib import FULL, figure

COLOURS = "real"


def box(c, x, tone):
    """An open fridge from the front, with its door on the right."""
    c.rounded_rect(x, 0.35, x + 3.2, 5.6, 0.12, fill=tint(STEEL, 0.75), color=STEEL, width=1.4)
    c.polygon([(x + 0.25, 0.65), (x + 2.95, 0.65), (x + 2.95, 5.3), (x + 0.25, 5.3)], fill=tint(tone, 0.93), color=STEEL, width=0.8)
    c.polygon([(x + 3.25, 0.35), (x + 4.05, 0.05), (x + 4.05, 5.9), (x + 3.25, 5.6)], fill=tint(STEEL, 0.82), color=STEEL, width=1.4)
    for y in (2.2, 3.75):
        c.segment((x + 0.25, y), (x + 2.95, y), color=STEEL, width=1.3)


@figure("f2-13-fridge", size=(0.9 * FULL, 3.1), kind="drawing",
        alt="Left: an ordinary fridge with an open door. Inside are a lamp at the top, a switch at the edge of the door, an apple and a sandwich, and a flask with an open neck. Dots of vapour "
            "fill the box. A cross. Right: a fridge with a plate, laboratory only, no food. It has no lamp and no switch inside, and three closed bottles stand in trays. A tick.")
def fridges(c):
    c.view(0, 12.06, -0.5, 6.27)
    box(c, 0.5, WATER)
    c.circle((2.1, 5.12), 0.17, fill="#F7D25C", color=HOT, width=1.0)
    for dx, dy in ((-0.34, -0.1), (-0.2, -0.3), (0, -0.36), (0.2, -0.3), (0.34, -0.1)):
        c.segment((2.1 + 0.62 * dx, 5.12 + 0.62 * dy), (2.1 + dx, 5.12 + dy), color=HOT, width=0.8)
    c.rounded_rect(3.33, 4.55, 3.5, 4.85, 0.03, fill=HOT, color=None)
    c.circle((1.3, 2.5), 0.28, fill="#C4483C", color="#8E2F26", width=0.8)
    c.segment((1.3, 2.76), (1.37, 2.95), color="#6B4A2A", width=1.4)
    c.polygon([(1.9, 2.24), (3.0, 2.24), (2.95, 2.75)], fill="#E8CF9A", color="#A9772F", width=0.9)
    c.segment((1.92, 2.3), (2.97, 2.6), color="#5C8A3A", width=1.6)
    c.polygon([(1.38, 0.68), (2.82, 0.68), (2.47, 1.15), (1.73, 1.15)], fill=tint(SOLVENT, 0.55), color=None)
    c.path([(1.95, 1.95), (1.95, 1.45), (1.38, 0.68), (2.82, 0.68), (2.25, 1.45), (2.25, 1.95)], width=1.1)
    for px, py in ((2.1, 2.07), (1.6, 1.75), (2.6, 1.6), (0.95, 1.5), (3.1, 1.95), (1.0, 3.2), (1.75, 3.35), (2.45, 3.1), (3.15, 3.4), (0.95, 4.2), (1.5, 4.55), (2.3, 4.35), (2.95, 4.15), (2.75, 4.95), (1.15, 4.95), (3.0, 1.1), (0.95, 0.95)):
        c.circle((px, py), 0.05, fill=SOLVENT, color=None)
    for p, q, text in (((4.75, 5.12), (2.5, 5.12), "lamp"), ((4.75, 4.7), (3.56, 4.7), "switch"), ((4.75, 2.5), (3.05, 2.45), "lunch"), ((4.75, 1.2), (2.7, 1.1), ["liquid that", "burns"])):
        c.segment(p, q, color="muted", width=0.8)
        words(c, p[0] + 0.05, p[1] + (0.17 if isinstance(text, list) else 0), text, pos="right", color=HOT)
    box(c, 7.35, GOOD)
    for x, y, up in ((8.2, 0.75, 1), (9.7, 0.75, 1), (8.95, 2.3, 0)):
        tray(c, x - 0.52, x + 0.52, y, 0.25)
        bottle(c, x, y + 0.05, (), SOLVENT if up else GOOD, w=0.8, h=1.2)
    words(c, 8.95, 4.6, ["laboratory only", "no food"], color=GOOD, step=0.42)
    words(c, 2.1, -0.2, "an ordinary fridge", color=HOT)
    words(c, 8.95, -0.2, "a fridge built for it", color=GOOD)
    c.path([(3.75, -0.42), (4.15, -0.02)], color=HOT, width=2.4)
    c.path([(3.75, -0.02), (4.15, -0.42)], color=HOT, width=2.4)
    c.path([(10.75, -0.25), (10.9, -0.42), (11.2, -0.05)], color=GOOD, width=2.4)

"""P4, Chapter 13, fig:jum-two-flashes. The first flash makes the hidden substance, the second one looks."""

from _p4_13 import FULL, HIDDEN, LIGHT, PUSH, USED, beam, bulb, lines, page, tint, UNDER, way

from chb.figlib import figure


@figure("p4-13-two-flashes", size=(FULL, 2.4), kind="apparatus",
        alt="A long cell lies in the middle. A long lamp over it sends the first flash down on all of it. At the left a small lamp sends the second flash along the cell. Behind the cell stands a "
            "prism that spreads the light on a plate, and the plate has two dark bands.")
def flashes(c):
    page(c, FULL, 2.4)
    y = 2.6
    c.polygon([(3.0, y - 0.5), (8.0, y - 0.5), (8.0, y + 0.5), (3.0, y + 0.5)], fill=tint(HIDDEN, 0.75), color="ink", width=1.2)
    c.rounded_rect(3.2, 5.0, 7.8, 5.5, 0.2, color=PUSH, fill=tint(PUSH, 0.75), width=1.2)
    c.text((8.0, 5.25), "first flash: it makes X", pos="right", gap=0, color=PUSH)
    for x in (3.7, 4.6, 5.5, 6.4, 7.3):
        way(c, (x, 4.85), (x, 3.25), color=PUSH, width=1.8)
    bulb(c, 0.9, y, 0.3)
    lines(c, 0.1, y + 1.55, "second flash,", "a little later:", "it looks", pos="right", color=LIGHT)
    beam(c, (1.6, y), (2.9, y))
    beam(c, (8.1, y), (9.2, y))
    c.polygon([(9.1, y - 0.65), (10.4, y - 0.65), (9.75, y + 0.65)], fill=tint("ink", 0.9), width=1.1)
    c.text((9.75, y - 1.0), "prism", pos="center")
    px, py0, py1 = 12.1, 0.75, 4.2
    for u in (0.0, 0.5, 1.0):
        c.segment((9.95, y), (px, py0 + (py1 - py0) * u), color=LIGHT, width=0.8)
    c.polygon([(px, py0), (px + 0.6, py0), (px + 0.6, py1), (px, py1)], fill=tint(LIGHT, 0.8), width=1.1)
    for q in (0.3, 0.68):
        a = py0 + (py1 - py0) * q
        c.polygon([(px, a), (px + 0.6, a), (px + 0.6, a + 0.35), (px, a + 0.35)], fill=tint("ink", 0.3), color=None)
    c.text((px + 0.3, 0.4), "plate", pos="center")
    c.label((5.5, y), "\\mathrm{X\\ everywhere\\ in\\ the\\ cell}", pos="center", color=HIDDEN)
    c.text((5.5, y - 0.95), "cell", pos="center")

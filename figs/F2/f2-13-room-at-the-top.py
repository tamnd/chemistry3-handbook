"""F2, Chapter 13, fig:was-room. The same bottle on a cool morning and in the sun: filled to the brim, and filled to the line."""

from _f2_01 import HOT
from _f2_13 import GOOD, SOLVENT, waste, words

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("f2-13-room-at-the-top", size=(FULL, 2.6), kind="drawing",
        alt="Four waste bottles. Left pair: a bottle filled to the brim on a cool morning, and the same bottle in the sun, where liquid runs out at the cap. Right pair: a bottle filled to "
            "the line at four fifths in the morning, and in the sun, where the level is a little higher and there is still room.")
def room(c):
    c.view(0, 13.4, 0, 5.8)
    c.segment((0.1, 1.55), (13.3, 1.55), width=1.0)
    for x, level, sun in ((1.7, 1.0, False), (4.9, 1.0, True), (8.5, 0.8, False), (11.7, 0.816, True)):
        waste(c, x, 1.6, 1.7, 3.3, level, SOLVENT)
        if level == 1.0:
            c.polygon([(x - 0.85, 1.6 + 0.76 * 3.3), (x + 0.85, 1.6 + 0.76 * 3.3), (x + 0.34, 1.6 + 0.88 * 3.3), (x - 0.34, 1.6 + 0.88 * 3.3)], fill="#E1B5A3", color=None)
        if sun:
            c.circle((x + 1.35, 5.2), 0.3, fill="#F2B632", color=None)
        if sun and level == 1.0:
            for u, v in ((-0.6, 4.3), (0.62, 4.25), (-0.98, 3.6), (0.98, 3.4), (0.98, 2.6), (-0.98, 2.3)):
                c.circle((x + u, v), 0.09, fill=SOLVENT, color=None)
        words(c, x, 1.1, "35 °C" if sun else "15 °C")
    words(c, 3.3, 0.5, "filled to the brim: no room to grow", color=HOT)
    words(c, 10.1, 0.5, "filled to the line: room is left", color=GOOD)

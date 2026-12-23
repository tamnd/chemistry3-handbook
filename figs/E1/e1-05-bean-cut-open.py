"""E1, Chapter 5, fig:tea-bean. A coffee bean in an electron microscope, and a drawing of the rooms in it."""

import random

from _e1_05 import CREMA, GREY, MILD, lines, page, say, tint

from chb.figlib import FILL, FULL, figure, photo
from chb.figlib import physics as ph


@figure("e1-05-bean-cut-open", size=(FULL, 2.55), kind="photograph",
        alt="Left a photograph of a whole coffee bean in an electron microscope, coloured brown, with its long groove and a rough skin. Right a drawing of the inside: "
            "rooms with thick walls beside each other, a cut edge at the left with open rooms, and an arrow for the width of a room, 30 to 60 thousandths of a millimetre.")
def bean(c):
    page(c, FULL, 2.55)
    photo.show(c, photo.read("photos/coffee-bean-sem"), 5.9, (0, 5.95), credit=False)
    say(c, 2.95, 6.25, "a whole bean")
    say(c, 0, 0.75, "Photograph: Heiti Paves, 2020, CC BY 4.0", "mutedtext", "right")
    x0, y0, w, h = 6.75, 1.35, 0.86, 0.88
    dice = random.Random(3)
    c.path([(x0 - 0.12, y0 - 0.12), (x0 + 5 * w + 0.1, y0 - 0.12), (x0 + 5 * w + 0.1, y0 + 5 * h + 0.12), (x0 - 0.12, y0 + 5 * h + 0.12)], closed=True, color=None,
           fill=MILD, layer=FILL)
    for j in range(5):
        for i in range(5):
            x, y = x0 + w * i, y0 + h * j
            q = [(x + 0.07 + 0.07 * dice.random(), y + 0.07 + 0.06 * dice.random()), (x + w - 0.07 - 0.06 * dice.random(), y + 0.07 + 0.06 * dice.random()),
                 (x + w - 0.06 - 0.07 * dice.random(), y + h - 0.08 - 0.06 * dice.random()), (x + 0.08 + 0.06 * dice.random(), y + h - 0.07 - 0.06 * dice.random())]
            if i == 0:
                q[0], q[3] = (x - 0.2, q[0][1]), (x - 0.2, q[3][1])
            c.path(q, closed=True, color=None, fill="white" if i == 0 else tint(CREMA, 0.45))
    say(c, 9.3, 6.25, "the rooms inside, drawn")
    ph.dimension(c, (x0 + 2 * w + 0.12, y0 + 2.5 * h), (x0 + 3 * w - 0.1, y0 + 2.5 * h), "", ext=False)
    lines(c, 11.3, 4.1, ("30 to 60", "thousandths", "of a mm"), pos="right")
    c.segment((x0 + 2.75 * w, y0 + 2.5 * h), (11.25, 3.7), color=GREY, width=0.6)
    say(c, 6.75, 0.75, "cut and open", pos="right")
    say(c, 9.6, 0.75, "closed", pos="right")

"""S13, Chapter 7, fig:roo-two-in-a-room. One room with no, one and two electrons. A third one does not fit."""

from _s13 import page
from _s13_07 import cross, room

from chb.figlib import FULL, boxes, figure


@figure("s13-07-two-in-a-room", size=(FULL, 1.05), kind="orbital",
        alt="Four boxes. The first is empty. The second has one arrow up. The third has two arrows, one up and one down. The fourth has three "
            "arrows and a red cross through it.")
def rooms(c):
    page(c, FULL, 1.05)
    side = 1.45
    for k, (held, words) in enumerate((("", "empty"), ("u", "one electron"), ("ud", "full"), (None, "impossible"))):
        x = 0.95 + 3.4 * k
        room(c, x, 0.85, held or "", side, width=1.3)
        if held is None:
            boxes.spin(c, x + side / 2, 0.85 + side / 2, "udu", side)
            cross(c, x + side / 2, 0.85 + side / 2, 0.62, 1.8)
        c.text((x + side / 2, 0.42), words, pos="center")

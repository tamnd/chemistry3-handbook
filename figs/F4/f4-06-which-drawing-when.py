"""F4, Chapter 6, fig:dep-which. Five drawings, with what each shows best and what it hides."""

import numpy as np
from _f4_06 import draw_chair, hand, haworth, page

from chb.figlib import FULL, figure

ROWS = (("wedges", "the hand of one centre", "how far a bond is turned"),
        ("Newman", "the turn of one bond", "all the other bonds"),
        ("chair", "the shape of a ring of six", "that the ring can flip"),
        ("Fischer", "the hands of a long chain", "the shape of the chain"),
        ("Haworth", "up and down round a ring", "the bend of the ring"))


@figure("f4-06-which-drawing-when", size=(FULL, 3.35), aspect="auto", kind="drawing",
        alt="A table with five rows, each with a small drawing. Wedges show the hand of one centre and hide the turn of a bond. "
            "Newman shows the turn of one bond and hides the other bonds. The chair shows the shape of a ring and hides that "
            "the ring can flip. Fischer shows the hands of a long chain and hides its shape. Haworth shows up and down round a ring and hides its bend.")
def which_drawing_when(c):
    page(c, FULL, 3.35, low=0.0)
    top, step = 7.15, 1.52
    for x, words in ((4.35, "drawing"), (7.2, "shows best"), (11.35, "hides")):
        c.text((x, 8.13), words, color="mutedtext")
    for k, (name, good, bad) in enumerate(ROWS):
        y = top - k * step
        c.segment((0.3, y + 0.76), (13.1, y + 0.76), color="light", width=0.6)
        c.text((4.35, y), name, color="accent")
        c.text((7.2, y), good)
        c.text((11.35, y), bad)
        o = np.array([1.75, y])
        if k == 0:
            hand(c, o - (0, 0.05), {"COOH": (205, "-"), "CH3": (-25, "-"), "NH2": (65, "w"), "H": (115, "h")}, want="L", size=0.6)
        elif k == 1:
            c.circle(o, 0.28, width=1.0)
            for a in range(3):
                t, b = np.radians(90 - 120 * a), np.radians(30 - 120 * a)
                c.segment(o, o + 0.58 * np.array([np.cos(t), np.sin(t)]), width=1.0)
                c.segment(o + 0.28 * np.array([np.cos(b), np.sin(b)]), o + 0.58 * np.array([np.cos(b), np.sin(b)]), width=1.0)
        elif k == 2:
            draw_chair(c, o, {}, size=0.8, line=1.1)
        elif k == 3:
            for t in (0.27, -0.27):
                c.segment(o + (-0.45, t), o + (0.45, t), width=1.0)
            c.segment(o + (0, 0.62), o - (0, 0.62), width=1.0)
        else:
            haworth(c, o, {}, size=0.72)

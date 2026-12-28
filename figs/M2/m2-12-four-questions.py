"""A sheet with the four questions for a published way."""

from _m2_making import *

ASK = (("What walks?", "which ions move, and which stay"), ("How far?", "a grain, a particle, a cell"), ("What helps?", "a shorter way or a faster walk"), ("How do they know?", "a measurement, not a colour"))


@figure("m2-12-four-questions", size=(FULL, 2.5), aspect="auto", kind="drawing",
        alt="A sheet of paper with four rows. 1: what walks, which ions move and which stay. 2: how far, a grain, a particle, a cell. 3: what helps, a shorter way or a faster walk. 4: how do they know, a measurement and not a colour. Behind each question there is an empty line for the answer.")
def sheet(c):
    page(c, FULL, 2.5)
    c.polygon([(0.5, 0.35), (12.9, 0.35), (12.9, 6.1), (0.5, 6.1)], fill="white", color=EDGE, width=1.4)
    for k, (a, b) in enumerate(ASK):
        y = 5.2 - 1.35 * k
        c.circle((1.2, y), 0.3, fill=tint(TEAL, 0.85), color=TEAL, width=1.2)
        words(c, 1.2, y, str(k + 1), colour=TEAL)
        words(c, 1.8, y + 0.02, a, "right")
        words(c, 1.8, y - 0.47, b, "right", "mutedtext")
        c.segment((7.4, y - 0.35), (12.5, y - 0.35), color=GREY, width=0.9)

"""E1, Chapter 13, fig:cla-better-than-what. Two numbers, with a cut axis and with a full one."""

from _e1 import page
from _e1_13 import BACK_SIDE, FRONT, GREY, note, quad

from chb.figlib import FULL, figure, tint

VALUES = (62, 65)


@figure("e1-13-better-than-what", size=(FULL, 2.5), kind="graph",
        alt="Two bar charts of the same numbers, 62 for the old shampoo and 65 for the new one. In the left chart the axis goes from 60 to 66, and the new bar is more "
            "than twice as high. In the right chart it goes from 0 to 100, and the bars are nearly equal.")
def charts(c):
    page(c, FULL, 2.5)
    for x0, low, high, by, words in ((1.2, 60, 66, 1, "axis from 60"), (8.1, 0, 100, 20, "axis from 0")):
        y0, h, w = 1.35, 4.0, 4.6
        for p in range(low, high + 1, by):
            y = y0 + h * (p - low) / (high - low)
            c.segment((x0, y), (x0 + w, y), color=tint(GREY, 0.65) if p > low else "ink", width=0.6 if p > low else 1.0)
            note(c, x0 - 0.12, y, str(p), "left")
        for k, v in enumerate(VALUES):
            x, top = x0 + 1.3 + 2.0 * k, y0 + h * (v - low) / (high - low)
            colour = (BACK_SIDE, FRONT)[k]
            quad(c, x - 0.6, y0, x + 0.6, top, color=colour, width=1.0, fill=tint(colour, 0.55))
            note(c, x, top + 0.26, str(v), "center", colour)
            note(c, x, y0 - 0.32, ("old", "new")[k], "center")
        note(c, x0 + w / 2, y0 - 0.85, words, "center", "mutedtext")
        note(c, x0 + w / 2, y0 + h + 0.55, "shine, in points", "center")

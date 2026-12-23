"""E1, Chapter 4, fig:sun-back. A sun drawn on a back with sunscreen, in visible and in ultraviolet light."""

from _e1_04 import lines, page, say

from chb.figlib import FULL, figure, photo

COLOURS = "real"


@figure("e1-04-sun-on-a-back", size=(FULL, 2.35), kind="photograph",
        alt="Two photographs of one back. In visible light there is only skin. In ultraviolet light a sun with rays is there, drawn in dark lines of sunscreen.")
def back(c):
    page(c, FULL, 2.35)
    photo.show(c, photo.read("photos/sun-of-cream-on-a-back"), 9.0, (0, 5.85), credit=False)
    lines(c, 9.35, 5.2, ("One back,", "two photographs."), pos="right")
    lines(c, 9.35, 3.7, ("A cream for 30 is on it,", "and only the camera", "for ultraviolet light", "shows where."), pos="right")
    say(c, 0, 0.35, "Photograph: Andrew Steele, CC0 1.0", "mutedtext", "right")

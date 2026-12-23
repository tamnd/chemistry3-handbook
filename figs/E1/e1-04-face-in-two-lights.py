"""E1, Chapter 4, fig:sun-opening. One face in visible and in ultraviolet light, with sunscreen on one half."""

from _e1_04 import lines, page, say

from chb.figlib import FULL, figure, photo

COLOURS = "real"


@figure("e1-04-face-in-two-lights", size=(FULL, 2.95), kind="photograph",
        alt="Two photographs of one face. In visible light both halves look alike. In ultraviolet light the half with sunscreen is nearly black, and the half without it is light grey with freckles.")
def face(c):
    page(c, FULL, 2.95)
    photo.show(c, photo.read("photos/sunscreen-on-half-a-face"), 9.0, (0, 7.4), credit=False)
    lines(c, 9.35, 6.7, ("One face,", "two photographs."), pos="right")
    lines(c, 9.35, 5.2, ("The left one is made", "with visible light,", "the right one with", "ultraviolet light of", "340 to 355 nm."), pos="right")
    lines(c, 9.35, 2.4, ("The cream is on the", "half at the left of", "each picture."), pos="right")
    say(c, 0, 0.25, "Photograph: Spigget, CC BY-SA 3.0", "mutedtext", "right")

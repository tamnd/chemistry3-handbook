"""B1, Chapter 6, fig:hbn-three-views. Blood for the eye, as an iron atom in a ring, and as a share of taken seats."""

from _b1 import page
from _b1_06 import BRIGHT, DARK, LUNG, WORK, curve, dot, frame, load, side, words
from chb.figlib import FULL, figure, tint

COLOURS = "real"
H = 2.85


def tube(c, x, colour):
    """A small glass tube with blood in it."""
    c.rounded_rect(x - 0.42, 1.3, x + 0.42, 5.1, 0.4, fill="white", color="muted", width=1.0)
    c.rounded_rect(x - 0.36, 1.36, x + 0.36, 4.1, 0.34, fill=colour, color=None)
    c.segment((x - 0.2, 1.9), (x - 0.2, 3.7), color=tint(colour, 0.45), width=1.6)


@figure("b1-06-three-views-blood", size=(FULL, H), kind="three-views",
        alt="Three panels. Left, for the eye: two glass tubes, one with bright red and one with dark red blood. Middle, the molecule: a flat ring from the side with an iron atom, above with an oxygen molecule on it, below without. Right, numbers: an S curve of the taken seats against the pressure, with 97 of 100 in the lung and 32 of 100 in a working muscle.")
def f(c):
    page(c, FULL, H)
    for x, name in ((2.0, "the eye"), (6.35, "the molecule"), (10.9, "the numbers")):
        words(c, (x, 6.85), name, "center", "ink")
    for x in (4.15, 8.5):
        c.segment((x, 0.4), (x, 6.6), color="light", width=0.8)
    for x, colour, name, place in ((1.1, BRIGHT, "bright", "from the lung"), (2.95, DARK, "dark", "from a muscle")):
        tube(c, x, colour)
        words(c, (x, 5.55), name, "center", colour)
        words(c, (x, 0.85), place, "center")
    side(c, 6.35, 4.75, 0.82, True, names=False)
    words(c, (6.35, 6.25), "with oxygen", "center", BRIGHT)
    side(c, 6.35, 2.0, 0.82, False, names=False)
    words(c, (6.35, 2.6), "without it", "center", DARK)
    f = frame(c, 9.35, 1.3, 3.5, 4.2, xticks=(0, 5, 10), words=False)
    curve(c, f)
    words(c, (9.35, 5.95), "taken seats", "center")
    words(c, (11.1, 0.45), "pressure in kPa", "center")
    for p, colour, text, pos in ((LUNG, BRIGHT, "97 of 100", "below left"), (WORK, DARK, "32 of 100", "right")):
        dot(c, f(p, load(p)), colour, 0.1)
        words(c, f(p, load(p)), text, pos, colour, gap=5)

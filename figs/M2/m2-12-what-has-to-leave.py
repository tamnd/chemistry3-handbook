"""What leaves on the way from a wet gel to an oxide, as streams without numbers."""

from _m2_making import *


def stream(c, x0, y0, x1, y1, w, ink):
    """A stream with the width w from the left to the right, from the height y0 of its upper edge to y1."""
    up = [(x0 + (x1 - x0) * k / 24, y0 + (y1 - y0) * (1 - math.cos(math.pi * k / 24)) / 2) for k in range(25)]
    c.polygon(up + [(x, y - w) for x, y in reversed(up)], fill=tint(ink, 0.65), color=tint(ink, 0.4), width=0.6)


@figure("m2-12-what-has-to-leave", size=(FULL, 2.3), aspect="auto", kind="drawing",
        alt="A wide stream on the left, the wet gel, splits into three. The widest part goes up: the liquid. A narrower one goes up later: water and other parts that were bound in the net. The narrowest one goes on to the right: the oxide.")
def leave(c):
    page(c, FULL, 2.3)
    top = 4.3
    block(c, 0.4, top - 3.2, 1.9, top, BLUE, 0.65)
    stream(c, 1.9, top, 6.2, 5.55, 2.0, BLUE)
    stream(c, 1.9, top - 2.0, 6.2, 2.7, 1.2, TEAL)
    block(c, 6.2, 1.5, 7.4, 2.7, TEAL, 0.65)
    stream(c, 7.4, 2.7, 10.2, 3.15, 0.7, AMBER)
    stream(c, 7.4, 2.0, 10.2, 1.2, 0.5, TEAL)
    words(c, 1.15, 0.7, "wet gel")
    words(c, 6.4, 4.55, "the liquid: most of it", "right", BLUE)
    words(c, 6.8, 1.1, "dry gel")
    words(c, 10.4, 2.8, "water and other", "right", AMBER)
    words(c, 10.4, 2.38, "parts of the net", "right", AMBER)
    words(c, 10.4, 0.95, "the oxide", "right", TEAL)
    note(c, 0.4, 0.2, "widths invented", "right")

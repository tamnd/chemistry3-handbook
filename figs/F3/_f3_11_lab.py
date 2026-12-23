"""Shared by the figures of F3, Chapter 11, for the lab with the salt water: the bottles, the scale with a cup, and the safety glasses."""

from _f3_11 import IN, OUT, tint

WATER = tint(IN, 0.72)           # salt water, and the colour of all water in the lab
TAP = tint("#2F7050", 0.72)      # tap water, where the two have to be told apart


def box(c, x0, y0, x1, y1, fill="white", width=0.9, color="ink"):
    c.polygon([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], fill=fill, color=color, width=width)


def label(c, x, y, w=2.5):
    """The label of a bottle with salt water, its middle at (x, y)."""
    box(c, x - w / 2, y - 0.52, x + w / 2, y + 0.52, width=0.7)
    c.text((x, y + 0.24), "salt water", pos="center", size="footnotesize")
    c.text((x, y - 0.24), "do not drink", pos="center", size="footnotesize", color=OUT)


def scale(c, x, y, words, w=2.9):
    """A kitchen scale with its foot at the middle (x, y). It returns the height of the pan."""
    box(c, x - w / 2, y, x + w / 2, y + 0.6, fill=tint("ink", 0.85))
    box(c, x - 0.75, y + 0.09, x + 0.75, y + 0.51, width=0.6)
    c.text((x, y + 0.3), words, pos="center", size="footnotesize")
    box(c, x - 0.42 * w, y + 0.6, x + 0.42 * w, y + 0.72, fill=tint("ink", 0.6), width=0.6)
    return y + 0.72


def cup(c, x, y, fill=WATER):
    """A light plastic cup, partly filled."""
    c.polygon([(x - 0.6, y), (x + 0.6, y), (x + 0.68, y + 0.75), (x - 0.68, y + 0.75)], fill=fill, color=fill, width=0.2)
    c.path([(x - 0.8, y + 1.4), (x - 0.6, y), (x + 0.6, y), (x + 0.8, y + 1.4)], width=1.0)


def small_bottle(c, x, y, fill):
    """The small plastic bottle of way 3, full to the brim, or empty with fill="white". It is 2 wide and 2.9 high."""
    c.path([(x - 1.0, y), (x + 1.0, y), (x + 1.0, y + 1.95), (x + 0.4, y + 2.4), (x + 0.4, y + 2.9), (x - 0.4, y + 2.9), (x - 0.4, y + 2.4),
            (x - 1.0, y + 1.95)], closed=True, fill=fill, width=1.0)


def glasses(c, x, y):
    """Safety glasses from the front, 1.7 wide, their middle at (x, y), with the words beside them."""
    for side in (-1, 1):
        c.rounded_rect(x + side * 0.45 - 0.37, y - 0.24, x + side * 0.45 + 0.37, y + 0.24, 0.12, fill=tint(IN, 0.85), color="ink", width=1.0)
        c.segment((x + side * 0.82, y + 0.08), (x + side * 0.98, y + 0.18), width=1.6)
    c.segment((x - 0.08, y + 0.06), (x + 0.08, y + 0.06), width=1.2)
    c.text((x + 1.15, y), "everybody wears safety glasses", pos="right", gap=0, size="footnotesize")

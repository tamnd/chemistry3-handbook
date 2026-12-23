"""Shared by the figures of A2: the page in centimetres, the four witnesses with their colours and their signs, the marks,
and the strip of the fourteen questions that stands at the top of each chapter.

A witness has one colour and one sign on every page: the mass a bar, the infrared a wave, the carbon a filled circle, the
proton a ring. The sign repeats the colour, so that a figure reads in grey too.
"""

import math

from chb.figlib import tint

MASS, INFRARED, CARBON, PROTON = "#B45309", "#86198F", "#0F6868", "#1D4ED8"
WITNESS = {"mass": MASS, "infrared": INFRARED, "carbon": CARBON, "proton": PROTON}
MAPS = {"COSY": ("#1D4ED8", "solid"), "HSQC": ("#4D7C0F", "solid"), "HMBC": ("#C2410C", "dashed"), "NOE": ("#57534E", "dotted")}
OUT = "#6B7280"                          # a suspect that a clue has struck out
WRONG, RIGHT = "#BE123C", "#0F6868"
GREY = "#6B7280"
STRUT = r"\strut "                       # keeps the words of a row on one line

# the question of each chapter, in two short lines, and the colour of its witness
QUESTIONS = (
    (("strike", "out"), WRONG), (("how", "heavy"), MASS), (("count the", "chances"), MASS), (("what", "left"), MASS),
    (("which", "bonds"), INFRARED), (("how many", "kinds"), CARBON), (("what is", "around it"), PROTON),
    (("who lives", "next door"), PROTON), (("who", "left"), PROTON), (("what is", "joined"), CARBON),
    (("which", "place"), PROTON), (("which", "hand"), PROTON), (("how", "sure"), WRONG), (("write the", "verdict"), WRONG))


def page(c, width, height):
    """The canvas in centimetres, with the lower left corner at (0, 0). The sizes are those of the figure in inches."""
    c.view(0, 2.54 * width, 0, 2.54 * height)


def cross(c, x, y, r=0.16, colour=WRONG, width=1.6):
    """The mark of a wrong thing."""
    c.segment((x - r, y - r), (x + r, y + r), color=colour, width=width)
    c.segment((x - r, y + r), (x + r, y - r), color=colour, width=width)


def hook(c, x, y, r=0.2, colour=RIGHT, width=1.8):
    """The mark of a right thing."""
    c.path([(x - r, y), (x - 0.25 * r, y - 0.8 * r), (x + r, y + 0.9 * r)], color=colour, width=width)


def sign(c, who, x, y, r=0.2, colour=None):
    """The sign of a witness with its middle at (x, y): a bar, a wave, a filled circle or a ring."""
    ink = colour or WITNESS[who]
    if who == "mass":
        c.polygon([(x - 0.3 * r, y - r), (x + 0.3 * r, y - r), (x + 0.3 * r, y + r), (x - 0.3 * r, y + r)], color=ink, fill=ink, width=0.6)
    elif who == "infrared":
        c.path([(x + r * (t / 12 - 1), y + 0.55 * r * math.sin(math.pi * t / 6)) for t in range(25)], color=ink, width=1.8)
    elif who == "carbon":
        c.circle((x, y), 0.8 * r, color=ink, fill=ink)
    else:
        c.circle((x, y), 0.75 * r, color=ink, fill="white", width=2.0)


def strip(c, x0, x1, top, lit, h=0.98):
    """The questions of the fourteen chapters in two rows of seven fields, from x0 to x1 and from top down. lit are the
    numbers of the chapters in colour. The words of the fields before the first of them are black, because they are behind the
    reader, and the others are grey. Gives the middle of each field by its number."""
    lit = (lit,) if isinstance(lit, int) else tuple(lit)
    if not lit or not all(1 <= n <= 14 for n in lit):
        raise ValueError("a chapter of A2 has a number from 1 to 14")
    step, at = (x1 - x0) / 7, {}
    for k, (words, ink) in enumerate(QUESTIONS):
        n, on = k + 1, k + 1 in lit
        a, y = x0 + (k % 7) * step + 0.04, top - (k // 7) * (h + 0.1)
        b, colour = a + step - 0.08, ink if on else GREY
        c.rounded_rect(a, y - h, b, y, 0.1, color=colour, width=1.7 if on else 0.6, fill=tint(colour, 0.8 if on else 0.95))
        for j, w in enumerate(words):
            c.text(((a + b) / 2, y - h / 2 + 0.2 - 0.4 * j), STRUT + w, color=colour if on else "ink" if n < min(lit) else "mutedtext")
        at[n] = ((a + b) / 2, y - h / 2)
    return at


__all__ = ["CARBON", "GREY", "INFRARED", "MAPS", "MASS", "OUT", "PROTON", "QUESTIONS", "RIGHT", "STRUT", "WITNESS", "WRONG",
           "cross", "hook", "page", "sign", "strip", "tint"]

"""F4, Chapter 1, fig:nam-lab-setup. The first cup of the home lab on a pocket scale, and the things that wait beside it."""

from _f4_label import packet
from _f4_names import COUNT, MARK, STRUT, cup, heap, page, tint
from chb.figlib import BACK, FULL, figure
from chb.figlib import chem as ch

HIGH = 2.75


def paper(c, x, y, w, words):
    """A folded paper with a heap of powder and the name of the powder under it."""
    c.path([(x - w / 2, y + 0.42), (x, y), (x + w / 2, y + 0.42)], width=1.2)
    heap(c, x, y + 0.16, 0.62 * w, 0.42, grains=7)
    c.text((x, y + 0.95), STRUT + words)


def glasses(c, x, y):
    """Safety glasses from the front, with the middle at (x, y)."""
    for s in (-1, 1):
        c.rounded_rect(x + s * 0.72 - 0.6, y - 0.42, x + s * 0.72 + 0.6, y + 0.42, 0.2, fill=tint("#1D4ED8", 0.9), width=1.2)
    c.segment((x - 0.12, y + 0.12), (x + 0.12, y + 0.12), width=1.4)


@figure("f4-01-lab-two-powders", size=(FULL, HIGH), aspect="auto", kind="apparatus",
        alt="On the left a pocket scale with a light plate. On the plate stand a wide open cup with 100 g of vinegar and a folded paper "
            "with 2.00 g of baking soda. On the right the packets of baking soda and washing soda, each with its formula, a second open "
            "cup with 100 g of fresh vinegar, and safety glasses, with a note that gloves are worn too.")
def lab_two_powders(c):
    page(c, FULL, HIGH)
    c.segment((0.1, 0.75), (13.36, 0.75), color="muted", width=0.9, layer=BACK)
    # the scale, its plate, the first cup and the paper
    c.rounded_rect(1.5, 0.78, 5.9, 1.75, 0.12, fill="#F4F2EC", width=1.0)
    c.rounded_rect(2.6, 0.98, 4.8, 1.55, 0.06, fill="white", width=0.7)
    c.text((3.7, 1.265), STRUT + "steps of 0.01 g")
    c.path([(0.5, 2.05), (0.75, 1.83), (6.65, 1.83), (6.9, 2.05)], width=1.4)
    cup(c, 2.4, 1.92, 2.7, 3.3, level=0.24)
    c.text((2.4, 5.55), STRUT + "open cup")
    c.text((2.4, 3.2), STRUT + "vinegar, 100 g")
    paper(c, 5.4, 1.92, 2.0, "2.00 g")
    c.text((5.4, 3.4), STRUT + "baking soda", color=MARK)
    c.text((3.7, 0.4), STRUT + "one plate for the cup and the paper", color="mutedtext")
    # what waits beside it
    packet(c, 7.75, 4.55, 2.5, 1.75, "baking soda", [(ch.tex("NaHCO3", ""), True)], colour=MARK)
    packet(c, 10.75, 4.55, 2.5, 1.75, "washing soda", [(ch.tex("Na2CO3", ""), True)], colour=COUNT)
    c.text((10.5, 4.25), STRUT + "read the formula first", color="mutedtext")
    cup(c, 8.95, 0.78, 2.1, 2.55, level=0.24)
    c.text((8.95, 1.75), STRUT + "vinegar, 100 g")
    c.text((8.95, 3.65), STRUT + "the second cup")
    c.text((8.95, 0.4), STRUT + "fresh, for the other soda", color="mutedtext")
    glasses(c, 12.0, 1.4)
    c.text((12.0, 2.15), STRUT + "glasses, gloves on")

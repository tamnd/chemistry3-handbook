"""P1, Chapter 9, fig:bon-stick-in-the-mud. Two magnets as a model of a bond: the hands pay, and the click gives back."""

from _p1_09 import tint

from chb.figlib import FULL, figure
from chb.figlib import elements as el

IN, OUT = el.role("heat in"), el.role("heat out")
NORTH, SOUTH = "#C8553D", "#5B7DB1"


def magnet(c, x, y, w=2.0, h=0.6):
    """A bar magnet with its middle at (x, y), its north pole on the right."""
    for a, b, colour, letter in ((x - w / 2, x, SOUTH, "S"), (x, x + w / 2, NORTH, "N")):
        c.polygon([(a, y - h / 2), (b, y - h / 2), (b, y + h / 2), (a, y + h / 2)], fill=tint(colour, 0.45), width=0.8)
        c.text(((a + b) / 2, y), letter)


def hand(c, x, y, side):
    """A hand that holds a magnet from the side: four fingers and a thumb, drawn with round corners."""
    for k in range(4):
        c.rounded_rect(min(x, x + side * 0.75), y + 0.36 - 0.24 * k - 0.11, max(x, x + side * 0.75), y + 0.36 - 0.24 * k + 0.11,
                       0.1, fill="#F1D3B8", width=0.7)
    a, b = x + side * 0.62, x + side * 1.35
    c.rounded_rect(min(a, b), y - 0.5, max(a, b), y + 0.5, 0.16, fill="#F1D3B8", width=0.7)


@figure("p1-09-stick-in-the-mud", size=(FULL, 2.0), panels=2, kind="drawing",
        alt="Left, two hands pull two bar magnets apart, with arrows outward: you put energy in. Right, the same two "
            "magnets have come together with a click, with small lines around the place where they meet: energy comes out.")
def stick(a, b):
    for s in (-1, 1):
        magnet(a, s * 1.3, 0)
        hand(a, s * 2.12, 0, s)
        a.arrow((s * 1.9, 0.85), (s * 3.1, 0.85), color=IN, width=2.2)
        magnet(b, s * 1.01, 0)
    a.text((0, 0.95), "you pay", color=IN)
    for x, y, u, v in ((0, 0.42, 0, 0.4), (-0.22, 0.42, -0.2, 0.34), (0.22, 0.42, 0.2, 0.34), (0, -0.42, 0, -0.4),
                       (-0.22, -0.42, -0.2, -0.34), (0.22, -0.42, 0.2, -0.34)):
        b.segment((x, y), (x + u, y + v), color=OUT, width=1.6)
    b.text((0.75, 0.75), "click: energy comes out", pos="right", color=OUT)
    a.caption, b.caption = "apart", "together"

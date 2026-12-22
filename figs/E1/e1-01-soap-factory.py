"""E1, Chapter 1, fig:soa-soap-factory. The way from fat to a bar in a factory, in four pictures without amounts."""

from _e1 import page
from _e1_01 import CREAM, FAT, STRUT, WATER, ellipse, tint

from chb.figlib import FILL, FULL, figure

STEEL = "#C9CED6"


def vessel(c, x, layers):
    """A closed vessel on two feet, with the layers of what is in it: (height, colour) from below."""
    for dx in (-0.6, 0.6):
        c.segment((x + dx, 1.75), (x + dx, 1.35), color="ink", width=2.0)
    y = 1.75
    for h, colour in layers:
        c.path([(x - 0.85, y), (x + 0.85, y), (x + 0.85, y + h), (x - 0.85, y + h)], closed=True, color=None, fill=colour, layer=FILL)
        y += h
    c.path([(x - 0.85, 3.75), (x - 0.85, 1.75), (x + 0.85, 1.75), (x + 0.85, 3.75), *ellipse((x, 3.75), 0.85, 0.4, a0=0, a1=180)], closed=True, color="ink", width=1.2)


@figure("e1-01-soap-factory", size=(FULL, 2.2), kind="story",
        alt="Four pictures with arrows between them. A closed vessel in which fat and lye react. A closed vessel with soap floating on top of salt water "
            "with glycerol. A drum in which soap is dried and mixed. A press with finished bars.")
def soap_factory(c):
    page(c, FULL, 2.2)
    xs = (1.6, 5.0, 8.4, 11.85)
    vessel(c, xs[0], [(1.5, tint(FAT, 0.6))])
    c.segment((xs[0], 4.55), (xs[0], 2.2), color="ink", width=1.2)
    c.path(ellipse((xs[0], 2.2), 0.45, 0.12), closed=True, color="ink", width=0.9, fill=STEEL)
    c.rounded_rect(xs[0] - 0.3, 4.4, xs[0] + 0.3, 4.8, 0.05, color="ink", width=0.9, fill=STEEL)
    vessel(c, xs[1], [(0.95, tint(WATER, 0.65)), (0.75, CREAM)])
    c.segment((xs[1] - 0.85, 2.7), (xs[1] + 0.85, 2.7), color="ink", width=0.6)
    c.text((xs[1], 3.07), STRUT + "soap", pos="center")
    c.text((xs[1], 2.2), STRUT + "salt water", pos="center")
    x = xs[2]
    c.rounded_rect(x - 1.05, 2.1, x + 1.05, 3.6, 0.3, color="ink", width=1.2, fill=STEEL)
    for dx in (-0.75, 0.75):
        c.segment((x + dx, 2.1), (x + dx, 1.35), color="ink", width=2.0)
    c.path([(x - 0.8 + 0.2 * j, 2.85 + 0.3 * (-1) ** j) for j in range(9)], color="ink", width=1.1)
    c.arrow((x, 3.75), (x, 4.6), color="muted", width=0.9, dash="dashed")
    c.text((x + 0.1, 4.35), STRUT + "water", pos="right", color="mutedtext")
    x = xs[3]
    c.path([(x - 0.5, 3.4), (x + 0.5, 3.4), (x + 0.5, 3.9), (x - 0.5, 3.9)], closed=True, color="ink", width=1.0, fill=STEEL)
    c.segment((x, 3.9), (x, 4.7), color="ink", width=2.4)
    c.arrow((x + 0.8, 4.4), (x + 0.8, 3.5), color="muted", width=0.9)
    c.segment((x - 1.3, 2.0), (x + 1.3, 2.0), color="ink", width=1.6)
    for dx in (-0.85, 0, 0.85):
        c.rounded_rect(x + dx - 0.35, 2.05, x + dx + 0.35, 2.5, 0.1, color="#A08A50", width=0.9, fill=CREAM)
    for a, b in zip(xs, xs[1:]):
        c.arrow((a + 1.3, 2.85), (b - 1.3, 2.85), width=1.2)
    for x, one, two in zip(xs, ("fat and lye", "salt goes in,", "drying", "pressing"), ("react", "soap floats", "and mixing", "and cutting"), strict=True):
        c.text((x, 0.85), STRUT + one)
        c.text((x, 0.42), STRUT + two)

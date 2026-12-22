"""P2, Chapter 2, fig:sol-lab-setup. Everything for the two parts of the home lab, before the start. Not to one scale."""

from _p2_02 import CLEAR, DYE, dye_colour, glass, tint
from _p2_02_lab import ML

from chb.figlib import FULL, figure

PLATE = "#33506B"


def syringe(c, x, y, length, r, words):
    """A syringe with no needle, on its side, with its tip on the left."""
    c.path([(x - 0.35, y - 0.06), (x, y - 0.06), (x, y + 0.06), (x - 0.35, y + 0.06)], closed=True, width=0.6, fill="white")
    c.path([(x, y - r), (x + length, y - r), (x + length, y + r), (x, y + r)], closed=True, width=0.8, fill="white")
    c.segment((x + 0.25, y - 0.8 * r), (x + 0.25, y + 0.8 * r), width=2.0, color="muted")
    c.segment((x + 0.25, y), (x + length + 0.6, y), width=1.2, color="muted")
    c.segment((x + length + 0.6, y - r), (x + length + 0.6, y + r), width=1.4)
    for i in range(1, 6):
        c.segment((x + 0.25 + i * (length - 0.4) / 6, y + r), (x + 0.25 + i * (length - 0.4) / 6, y + 0.3 * r), width=0.5)
    if words:
        c.text((x + length / 2, y - r - 0.42), words)


@figure("p2-02-lab-setup", size=(FULL, 3.6), kind="apparatus",
        alt="Three rows. Top: a bottle of blue food colour, a glass with the stock, a 10 millilitre syringe, a kitchen "
            "scale with a glass on it, a small pocket scale, a phone and safety glasses. Middle: seven glasses from clear to blue, marked 0, 2, "
            "4, 6, 8, 10 and 12 millilitres, and an eighth with a question mark. Bottom: four cups with Epsom salt, "
            "washing soda, baking soda and citric acid, three small syringes, and a dark plate with sixteen empty places.")
def lab_setup(c):
    # what you use for the colours
    y = 7.0
    c.path([(0.2, y), (1.1, y), (1.1, y + 1.3), (0.85, y + 1.6), (0.45, y + 1.6), (0.2, y + 1.3)], closed=True, width=0.9, fill=DYE)
    c.path([(0.4, y + 1.6), (0.9, y + 1.6), (0.9, y + 2.05), (0.4, y + 2.05)], closed=True, width=0.7, fill="muted")
    c.text((0.65, y - 0.42), "food colour")
    glass(c, 2.9, y, 1.5, 2.0, 0.85, fill=dye_colour(1.0))
    c.text((3.65, y - 0.42), "stock")
    syringe(c, 5.6, y + 0.5, 1.9, 0.26, "10 mL")
    c.rounded_rect(9.0, y, 11.0, y + 0.5, 0.1, width=0.9, fill=tint("#5A6470", 0.7))
    c.segment((9.15, y + 0.58), (10.85, y + 0.58), width=1.2)
    glass(c, 9.5, y + 0.62, 1.0, 1.35, 0.7, fill=CLEAR)
    c.text((10.0, y - 0.42), "kitchen scale")
    c.rounded_rect(12.3, y, 13.35, y + 2.0, 0.12, width=1.0, fill="muted")
    c.path([(12.42, y + 0.22), (13.23, y + 0.22), (13.23, y + 1.78), (12.42, y + 1.78)], closed=True, width=0.4, fill="white")
    c.text((12.82, y - 0.42), "phone")
    for x in (14.7, 15.75):
        c.rounded_rect(x, y + 0.2, x + 0.85, y + 0.8, 0.22, width=1.0, fill="white")
    c.segment((15.55, y + 0.55), (15.75, y + 0.55), width=1.2)
    c.text((15.65, y - 0.42), "safety glasses")
    # the known glasses and the unknown one
    y = 3.7
    for k, v in enumerate([*ML, None]):
        x = 0.2 + 2.05 * k + (0.5 if v is None else 0)
        glass(c, x, y, 1.25, 1.75, 0.8, fill=dye_colour((7 if v is None else v) / 100) if v != 0 else CLEAR)
        c.text((x + 0.62, y - 0.42), "?" if v is None else f"{v} mL" if k else "0 mL")
    # the drops
    y = 0.4
    for k, (one, two) in enumerate((("Epsom", "salt"), ("washing", "{}soda"), ("baking", "soda"), ("citric", "acid"))):
        x = 0.2 + 1.75 * k
        glass(c, x, y, 1.1, 0.95, 0.65, fill=CLEAR)
        c.label((x + 0.55, y - 0.42), f"\\text{{\\strut {one}}}", pos="center")
        c.label((x + 0.55, y - 0.92), f"\\text{{\\strut {two}}}", pos="center")
    for k in range(3):
        syringe(c, 8.2, y - 0.1 + 0.4 * k, 1.5, 0.13, "1 mL" if not k else "")
    c.rounded_rect(8.2, y + 1.3, 10.2, y + 1.62, 0.08, width=0.9, fill=tint("#5A6470", 0.7))
    c.segment((8.4, y + 1.7), (10.0, y + 1.7), width=1.2)
    c.text((9.2, y + 2.05), "pocket scale")
    c.rounded_rect(12.0, y - 0.25, 16.6, y + 1.75, 0.15, color=None, fill=PLATE)
    for i in range(4):
        for j in range(4):
            c.circle((12.65 + 1.1 * j, y + 0.03 + 0.48 * i), 0.17, color="white", width=0.6)
    c.text((14.3, y - 0.65), "dark plate")

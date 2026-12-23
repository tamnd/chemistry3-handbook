"""F1, Chapter 13, fig:num-kitchen-setup. The things of the home lab with lemon juice and soda, on one scale."""

import math

from _f1_13_lab import JUICE, STROKES, TOTAL

from chb.figlib import BACK, FULL, figure, tint

GLASS, CLOUD, YELLOW, WATER = [(3.0, 0), (3.6, 12.5)], "#6B7280", "#E8D36B", "#2F6DB5"
UP, LOW = 23.6, 5.6                                    # the two floors, in cm; the drawing has one scale
STRIP = ("#C0392B", "#DD7A32", "#E3B93A", "#A9B84A", "#5E9A54", "#3B7F78", "#35658F", "#4E4A86")


def vessel(c, x, y, outline, liquid, colour):
    """An open glass that widens upward, with liquid (mL)."""
    (r0, _), (r1, high) = outline
    lo, hi = 0.0, high
    for _ in range(50):                                # the level at which a cone with its tip cut off holds the liquid
        z = (lo + hi) / 2
        r = r0 + (r1 - r0) * z / high
        lo, hi = (z, hi) if math.pi * z * (r0 * r0 + r0 * r + r * r) / 3 < liquid else (lo, z)
    r = r0 + (r1 - r0) * z / high
    c.polygon([(x - r0, y), (x + r0, y), (x + r, y + z), (x - r, y + z)], fill=colour, color="none", width=0)
    c.path([(x - r1, y + high), (x - r0, y), (x + r0, y), (x + r1, y + high)], width=1.0)
    return z


def syringe(c, x, y, name):
    c.polygon([(x - 1.4, y - 0.25), (x, y - 0.25), (x, y + 0.25), (x - 1.4, y + 0.25)], fill="white", width=0.7)
    c.polygon([(x, y - 0.8), (x + 7.4, y - 0.8), (x + 7.4, y + 0.8), (x, y + 0.8)], fill="white", width=0.8)
    c.segment((x + 1.0, y), (x + 9.8, y), width=1.2, color="muted")
    c.segment((x + 1.0, y - 0.65), (x + 1.0, y + 0.65), width=2.2, color="muted")
    c.segment((x + 7.4, y - 1.1), (x + 7.4, y + 1.1), width=1.2)
    c.segment((x + 9.8, y - 0.8), (x + 9.8, y + 0.8), width=1.6)
    c.text((x - 1.6, y), name, pos="left", gap=2)


@figure("f1-13-kitchen-setup", size=(FULL, 3.6), kind="apparatus",
        alt="A drawing of the things for the lab. Upper row: two lemons, a jar with 10 g of baking soda in 200 g of water on "
            "a kitchen scale, three syringes marked J, S and W, safety glasses, and strips of pH paper beside a scale of "
            "colours. Lower row: six tall open glasses with a low layer of yellow liquid, marked with 0, 2, 4, 6, 8 and 10 mL "
            "of soda solution. An arrow shows that most of each glass is left empty for the foam.")
def kitchen_setup(c):
    for y in (UP, LOW):
        c.segment((0, y), (62, y), color="muted", width=0.8, layer=BACK)

    def names(x, y, *lines):
        for i, line in enumerate(lines):
            c.text((x, y - 1.3 - 1.6 * i), line, pos="center")

    for x in (3.0, 9.0):                               # the lemons
        rim = [(-3.6, 2.2), (-2.9, 2.7), (-1.6, 4.0), (0, 4.4), (1.6, 4.0), (2.9, 2.7), (3.6, 2.2), (2.9, 1.7), (1.6, 0.4), (0, 0),
               (-1.6, 0.4), (-2.9, 1.7)]
        c.path([(x + 0.7 * u, UP + v) for u, v in rim], closed=True, smooth=True, width=0.9, fill="#EBCF4E")
    names(6.0, UP, "two lemons,", "60 mL of juice")
    x = 18.6                                           # the scale with the jar
    c.polygon([(x - 4.6, UP), (x + 4.6, UP), (x + 4.0, UP + 1.6), (x - 4.0, UP + 1.6)], fill=tint(CLOUD, 0.7), width=0.9)
    c.polygon([(x - 5.0, UP + 1.6), (x + 5.0, UP + 1.6), (x + 5.0, UP + 2.1), (x - 5.0, UP + 2.1)], fill="white", width=0.9)
    vessel(c, x, UP + 2.1, [(3.6, 0), (3.6, 9.5)], 203, tint(WATER, 0.78))
    c.text((x, UP + 4.7), "S", pos="center")
    names(x, UP, "10 g of baking soda", "in 200 g of water")
    for i, name in enumerate("JSW"):
        syringe(c, 28.6, UP + 7.6 - 2.9 * i, name)
    names(33.0, UP, "three syringes,", "10 mL each")
    x = 47.0                                           # the safety glasses
    for s in (x - 2.7, x + 2.7):
        c.rounded_rect(s - 2.3, UP + 1.6, s + 2.3, UP + 4.9, 1.1, width=1.0, fill=tint(WATER, 0.9))
    c.segment((x - 0.4, UP + 3.8), (x + 0.4, UP + 3.8), width=1.2)
    for a, b in ((x - 5.0, x - 5.7), (x + 5.0, x + 5.7)):
        c.segment((a, UP + 4.0), (b, UP + 3.5), width=1.2)
    names(x, UP, "safety glasses", "for each person")
    x = 57.6                                           # the paper and its scale
    c.polygon([(x - 3.0, UP), (x - 2.2, UP), (x - 2.2, UP + 8), (x - 3.0, UP + 8)], fill="white", width=0.7)
    c.polygon([(x - 3.0, UP), (x - 2.2, UP), (x - 2.2, UP + 1.8), (x - 3.0, UP + 1.8)], fill=STRIP[2], width=0.7)
    for k, colour in enumerate(STRIP):
        y = UP + 8.9 - 1.25 * k
        c.polygon([(x - 0.2, y), (x + 1.4, y), (x + 1.4, y + 1.05), (x - 0.2, y + 1.05)], fill=colour, width=0.5)
        c.text((x + 2.1, y + 0.5), str(k + 1), pos="right", gap=0)
    names(x, UP, "pH paper", "and its scale")

    for i, ml in enumerate(STROKES):
        x = 5.4 + 9.6 * i
        z = vessel(c, x, LOW, GLASS, TOTAL, YELLOW)
        names(x, LOW, f"{ml} mL of S")
        if i == 5:
            c.arrow((x + 1.7, LOW + z + 0.4), (x + 1.7, LOW + 12.2), color="muted", width=0.9)
            c.arrow((x + 1.7, LOW + 12.2), (x + 1.7, LOW + z + 0.4), color="muted", width=0.9)
            c.text((x - 1.0, LOW + 7.4), "for the", pos="center")
            c.text((x - 1.0, LOW + 5.8), "foam", pos="center")
    c.text((31, LOW - 4.4), f"In each glass: {JUICE} mL of lemon juice (J), the soda solution (S), and water (W) up to {TOTAL} mL.", pos="center")
    c.view(-0.8, 62.8, 0.2, 35.6)

"""S14, Chapter 8, fig:met-spoon-and-hand. Two spoons at 20 degrees C under a finger: where the heat goes."""

from _s14_08 import STRUT, page, tint

from chb.figlib import FULL, figure

HEAT, SKIN, WOOD, METAL = "#DC2626", "#EFC7A9", "#C99A62", "#C9D1D9"


@figure("s14-08-spoon-and-hand", size=(FULL, 2.55), kind="drawing",
        alt="A wooden spoon and a steel spoon, both at 20 degrees C, with a finger on each handle. In the wood two short arrows of heat stay near the finger. In the steel four "
            "long arrows run along the whole spoon, and more heat leaves the finger.")
def spoon_and_hand(c):
    page(c, FULL, 2.55)
    for y, colour, line, words, far in ((4.35, WOOD, "#6B4A1E", "wood, 20 °C", 0.75), (1.35, METAL, "#4B5563", "steel, 20 °C", 3.6)):
        n = 40
        import math

        bowl = [(10.9 + 1.55 * math.cos(math.radians(t)), y + 0.72 * math.sin(math.radians(t))) for t in range(-165, 166, 330 // n)]
        c.path([(1.0, y - 0.24), *bowl, (1.0, y + 0.24)], closed=True, fill=colour, color=line, width=1.0)
        steel = colour == METAL
        c.rounded_rect(4.0, y + 0.26, 5.5, y + 1.55, 0.45, fill=SKIN, color="#9A6B4B", width=0.9)
        for x in (4.45, 5.05) if not steel else (4.3, 4.6, 4.9, 5.2):
            c.arrow((x, y + 0.95), (x, y + (0.32 if not steel else 0.12)), color=HEAT, width=1.4 if not steel else 2.0)
        for s in (-1, 1):
            for dy in ((0.0,) if not steel else (-0.11, 0.11)):
                c.arrow((4.75 + 0.85 * s, y + dy), (4.75 + (0.85 + far * (1.0 if s > 0 else 0.62)) * s, y + dy), color=HEAT, width=1.4 if not steel else 2.0)
        c.text((5.75, y + 1.2), STRUT + words, pos="right", gap=0)
        c.text((5.75, y + 0.68), STRUT + ("the heat stays near the skin" if not steel else "the heat runs away"), pos="right", gap=0, color=tint(HEAT, 0.0))
    c.text((3.75, 5.55), STRUT + "finger", pos="left", gap=0)

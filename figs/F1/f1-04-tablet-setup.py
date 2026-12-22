"""F1, Chapter 4, fig:slo-tablet-setup. The things of the home lab with the fizzy tablet, on one scale (cm)."""

import math

from chb.figlib import BACK, FILL, FULL, figure, glass, tint

WATER, TAB = "#2F6DB5", "#D98A1F"


def vessel(c, x, y, outline, liquid=0.0):
    """An open vessel with the outline [(radius, height), ...] in cm and its water in mL, on the floor y."""
    ring = [(x - r, y + z) for r, z in reversed(outline)] + [(x + r, y + z) for r, z in outline]
    c.path(ring, closed=True, color=None, fill="white", layer=FILL)
    if liquid:
        glass.pour(c, outline, (x, y), glass.level(outline, liquid), WATER)
    c.path(ring, width=0.9)


def names(c, x, y, *lines):
    for i, line in enumerate(lines):
        c.text((x, y - 1.5 - 1.75 * i), line, pos="center")


@figure("f1-04-tablet-setup", size=(FULL, 2.6), kind="apparatus",
        alt="A drawing of the things for the home lab. On the left a jug with cold water and ice, and a cup of warm water with "
            "a thermometer. In the middle a pocket scale that shows 118.42 grams; on it a plate, and on the plate a wide "
            "plastic cup with 100 millilitres of water and a tablet beside it. Beside the scale a phone on a stand "
            "that films the display. On the right a spoon, a card and safety glasses.")
def tablet_setup(c):
    c.segment((0, 0), (62, 0), color="muted", width=0.8, layer=BACK)
    # the cold water and the warm water
    jug = [(0, 0), (4.0, 0), (4.4, 10)]
    vessel(c, 5, 0, jug, 380)
    top = glass.level(jug, 380)
    for x, a in ((2.6, 12), (5.1, -8), (7.4, 20)):
        q = [(math.cos(math.radians(a + t)), math.sin(math.radians(a + t))) for t in (45, 135, 225, 315)]
        c.path([(x + 1.3 * u, top - 0.5 + 1.3 * v) for u, v in q], closed=True, width=0.6, color=WATER, fill="white")
    names(c, 5, 0, "cold water", "with ice")
    vessel(c, 16, 0, [(0, 0), (3.2, 0), (3.9, 8)], 200)
    glass.thermometer(c, (17.0, 1.4), length=11.5, reading=0.55)
    names(c, 16, 0, "warm water,", "below 40 °C")
    # the scale with the plate, the cup and the tablet
    c.rounded_rect(24.5, 0, 40.5, 3.0, 0.5, width=1.0, fill="light")
    c.path([(28.2, 0.65), (36.8, 0.65), (36.8, 2.45), (28.2, 2.45)], closed=True, width=0.6, fill="white")
    c.text((32.5, 1.55), "118.42 g", pos="center")
    c.path([(26.0, 3.0), (39.0, 3.0), (39.0, 3.4), (26.0, 3.4)], closed=True, width=0.6, fill="muted")
    c.path([(25.0, 4.2), (25.6, 3.4), (39.4, 3.4), (40.0, 4.2)], width=1.5)
    cup = [(0, 0), (3.4, 0), (3.9, 6.6)]
    vessel(c, 30.4, 3.5, cup, 100)
    c.path([(35.8, 3.55), (38.2, 3.55), (38.2, 4.05), (35.8, 4.05)], closed=True, width=0.8, fill=tint(TAB, 0.35))
    c.segment((37.0, 7.3), (37.0, 4.5), width=0.7)
    c.text((35.6, 8.3), "tablet", pos="right", gap=0)
    names(c, 32.5, 0, "100 mL of water", "on the scale")
    # the phone, seen from its side: it looks at the display
    c.path([(43.6, 0), (47.4, 0), (45.6, 2.6)], closed=True, width=0.8, fill="muted")
    c.path([(44.1, 0.8), (45.0, 0.5), (47.0, 7.6), (46.1, 7.9)], closed=True, width=0.9, fill="light")
    for y in (0.9, 2.2):
        c.segment((44.6, 2.9), (41.2, y), color="muted", width=0.6, dash="dashed")
    names(c, 45.8, 0, "phone,", "films")
    # the spoon, the card and the glasses
    c.path([(51.2, 0.5), (52.4, 0.1), (53.6, 0.5), (57.6, 1.1)], width=1.4, smooth=True)
    c.path([(52.0, 3.2), (57.0, 3.2), (57.0, 6.2), (52.0, 6.2)], closed=True, width=0.8, fill="white")
    c.text((54.5, 4.7), "card", pos="center")
    for x in (52.2, 57.2):
        c.rounded_rect(x - 2.2, 8.4, x + 2.2, 11.6, 1.1, width=1.0, fill=tint(WATER, 0.9))
    c.segment((54.4, 10.4), (55.0, 10.4), width=1.2)
    for a, b in ((50.0, 49.2), (59.4, 60.2)):
        c.segment((a, 10.6), (b, 10.2), width=1.2)
    names(c, 54.7, 0, "spoon, card,", "safety glasses")

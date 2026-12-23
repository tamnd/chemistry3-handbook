"""E1, Chapter 13, fig:cla-water-and-air-too. Water and oxygen, each in three amounts, without a number."""

from _e1 import page
from _e1_13 import BACK_SIDE, CAN, GREY, WARN, note
from _e1_13b import curve

from chb.figlib import FILL, FULL, figure, tint


def glass(c, x, y, level, k=1.0):
    """A glass with its foot at (x, y), filled up to the share `level`, k times as large."""
    if level:
        top = 1.35 * level
        c.path([(x + k * u, y + k * v) for u, v in ((-0.36, 0), (0.36, 0), (0.36 + 0.1037 * top, top), (-0.36 - 0.1037 * top, top))], closed=True, color=None,
               fill=tint(CAN, 0.55), layer=FILL)
    c.path([(x + k * u, y + k * v) for u, v in ((-0.5, 1.35), (-0.36, 0), (0.36, 0), (0.5, 1.35))], color="ink", width=1.1)


@figure("e1-13-water-and-air-too", size=(FULL, 2.7), kind="drawing",
        alt="Two rows with three steps from too little over enough to too much. Water: an empty glass, a full glass, and many full glasses in a short time. "
            "Oxygen: thin air on a high mountain, the air around us, and nearly pure oxygen from a bottle without a doctor.")
def steps(c):
    page(c, FULL, 2.7)
    cols = (3.9, 7.5, 11.1)
    for x, t, colour in zip(cols, ("too little", "enough", "too much"), (WARN, BACK_SIDE, WARN)):
        c.rounded_rect(x - 1.6, 0.15, x + 1.6, 6.05, 0.15, color=None, fill=tint(colour, 0.92), layer=FILL)
        note(c, x, 6.4, t, "center", colour)
    note(c, 0.3, 4.75, "water")
    note(c, 0.3, 1.85, "oxygen")
    c.segment((0.3, 3.2), (13.1, 3.2), color=GREY, width=0.6)
    glass(c, cols[0], 4.15, 0)
    glass(c, cols[1], 4.15, 0.85)
    for k in range(5):
        glass(c, cols[2] - 1.1 + 0.55 * k, 4.15 + 0.9 * (k % 2), 0.85, 0.62)
    for x, t in zip(cols, ("nothing to drink", "over a day", "glass after glass, fast")):
        note(c, x, 3.65, t, "center")
    x = cols[0]
    c.path([(x - 1.3, 1.2), (x - 0.35, 2.75), (x + 0.1, 2.05), (x + 0.45, 2.5), (x + 1.3, 1.2)], closed=True, color=GREY, width=1.0, fill=tint(GREY, 0.6), layer=FILL)
    c.path([(x - 0.35, 2.75), (x - 0.58, 2.37), (x - 0.35, 2.47), (x - 0.14, 2.42)], closed=True, color=GREY, width=0.8, fill="white")
    note(c, x, 0.65, "a high mountain", "center")
    x = cols[1]
    c.path([(x - 0.9, 1.2), (x - 0.9, 1.95), (x - 0.35, 2.5), (x + 0.2, 1.95), (x + 0.2, 1.2)], closed=True, color=GREY, width=1.0, fill="white", layer=FILL)
    c.segment((x + 0.75, 1.2), (x + 0.75, 1.7), color="#8A6D00", width=2.2)
    c.circle((x + 0.75, 2.05), 0.42, color=BACK_SIDE, width=1.0, fill=tint(BACK_SIDE, 0.6), layer=FILL)
    note(c, x, 0.65, "the air around you", "center")
    x = cols[2]
    c.rounded_rect(x - 0.9, 1.2, x - 0.3, 2.5, 0.2, color="ink", width=1.0, fill=tint(CAN, 0.8), layer=FILL)
    c.segment((x - 0.6, 2.5), (x - 0.6, 2.75), color="ink", width=2.0)
    curve(c, x - 0.05, 2.65, 0.55, 0.35, 180, 360, color=GREY, width=1.3)
    c.path([(x + 0.5, 2.65), (x + 0.95, 2.5), (x + 0.95, 1.75), (x + 0.5, 1.6)], closed=True, color="ink", width=1.0, fill=tint(GREY, 0.75), layer=FILL)
    note(c, x, 0.88, ["from a bottle,", "without a doctor"], "center")

"""P2, Chapter 3, fig:hea-lab-table. All things of the two cups at home, on one scale, with their amounts."""

from _p2_03 import HEAT_IN, HEAT_OUT, RED, WATER

from chb.figlib import BACK, FILL, FULL, figure, glass, tint

UP, LOW = 24.0, 4.4                                    # the floors of the two rows, in cm: the drawing has one scale
CUP = [(0, 0), (3.4, 0), (4.6, 12.0)]                  # a light plastic cup of half a litre
assert 500 < glass.volume(CUP) < 640
SMALL = [(0, 0), (2.0, 0), (2.6, 5.0)]


def vessel(c, x, y, outline, liquid, colour):
    """An open cup with the outline [(radius, height), ...] in cm and its liquid in mL, on the floor y."""
    ring = [(x - r, y + z) for r, z in reversed(outline)] + [(x + r, y + z) for r, z in outline]
    c.path(ring, closed=True, color=None, fill="white", layer=FILL)
    glass.pour(c, outline, (x, y), glass.level(outline, liquid), colour)
    c.path(ring, width=0.9)


def names(c, x, y, *lines):
    for i, line in enumerate(lines):
        c.text((x, y - 1.5 - 1.75 * i), line, pos="center")


def bag(c, x, y, w, h, fill):
    c.path([(x - w / 2, y), (x + w / 2, y), (x + w / 2 - 0.2, y + h), (x - w / 2 + 0.2, y + h)], closed=True, width=0.8, fill=fill)
    c.segment((x - w / 2 + 0.15, y + 0.85 * h), (x + w / 2 - 0.15, y + 0.85 * h), width=0.5)


def stick(c, x, y, h, reading):
    """A thermometer that stands in a cup, with its thread up to the part `reading`."""
    c.path([(x - 0.22, y), (x + 0.22, y), (x + 0.22, y + h), (x - 0.22, y + h)], closed=True, width=0.6, fill="white")
    c.segment((x, y), (x, y + reading * h), color=RED, width=1.4)
    c.circle((x, y), 0.36, width=0.6, fill=RED)


@figure("p2-03-lab-table", size=(FULL, 3.6), kind="apparatus",
        alt="A drawing of all the things for the two cups. Upper row: 20 grams of citric acid, 24 grams of baking soda, a "
            "bottle with 100 grams of peroxide, 7 grams of dry yeast, a pocket scale, safety glasses and a phone as a "
            "stopwatch. Lower row, on a tray: a tall cup of half a litre with the clear acid solution, a paper with 8 "
            "grams of soda beside it, and a second tall cup with peroxide and a small cup with yeast in water beside it. "
            "In each tall cup stands a thermometer, and the liquid fills less than a third of the cup.")
def lab_table(c):
    for y in (UP, LOW):
        c.segment((0, y), (62, y), color="muted", width=0.8, layer=BACK)
    # what you need
    bag(c, 5, UP, 5.0, 7.0, tint(HEAT_IN, 0.88))
    names(c, 5, UP, "citric acid", "20 g")
    c.path([(12.0, UP), (17.4, UP), (17.4, UP + 8.0), (12.0, UP + 8.0)], closed=True, width=0.9, fill=tint(HEAT_IN, 0.7))
    c.segment((12.0, UP + 6.6), (17.4, UP + 6.6), width=0.5)
    names(c, 14.7, UP, "baking soda", "24 g")
    x, r, h = 24.0, 2.5, 11.0
    c.path([(x - r, UP), (x + r, UP), (x + r, UP + 0.7 * h), (x + 0.45 * r, UP + 0.84 * h), (x - 0.45 * r, UP + 0.84 * h),
            (x - r, UP + 0.7 * h)], closed=True, width=0.9, fill=tint(HEAT_OUT, 0.55))
    c.path([(x - 0.55 * r, UP + 0.84 * h), (x + 0.55 * r, UP + 0.84 * h), (x + 0.55 * r, UP + h), (x - 0.55 * r, UP + h)],
           closed=True, width=0.7, fill="muted")
    names(c, 24, UP, "peroxide 3 \\%", "100 g")
    bag(c, 33, UP, 4.2, 5.6, tint(HEAT_OUT, 0.8))
    names(c, 33, UP, "dry yeast", "7 g")
    c.rounded_rect(38.0, UP, 46.0, UP + 1.7, 0.3, width=0.9, fill="light")
    c.path([(38.8, UP + 1.7), (45.2, UP + 1.7), (45.2, UP + 2.1), (38.8, UP + 2.1)], closed=True, width=0.7, fill="muted")
    c.label((42, UP + 0.85), "0.00", pos="center", size="footnotesize")
    names(c, 42, UP, "pocket scale", "to 0.01 g")
    for g in (49.4, 54.0):
        c.rounded_rect(g - 2.0, UP + 5.0, g + 2.0, UP + 8.0, 1.0, width=1.0, fill=tint(WATER, 0.9))
    c.segment((51.4, UP + 6.9), (52.0, UP + 6.9), width=1.2)
    for a, b in ((47.4, 46.6), (56.0, 56.8)):
        c.segment((a, UP + 7.1), (b, UP + 6.7), width=1.2)
    c.rounded_rect(47.4, UP, 55.8, UP + 4.0, 0.6, width=1.0, fill="muted")
    c.path([(48.2, UP + 0.5), (55.0, UP + 0.5), (55.0, UP + 3.5), (48.2, UP + 3.5)], closed=True, width=0.5, fill="white")
    c.label((51.6, UP + 2.0), "0{:}10", pos="center", size="footnotesize")
    names(c, 52.8, UP, "glasses for the eyes,", "stopwatch")
    # the two cups, ready for the mixing
    for x0, x1 in ((2.0, 29.5), (32.5, 60.0)):
        c.path([(x0, LOW + 1.3), (x0 + 0.8, LOW), (x1 - 0.8, LOW), (x1, LOW + 1.3)], width=1.5, color="muted")
    floor = LOW + 0.3
    vessel(c, 9.5, floor, CUP, 107, WATER)
    stick(c, 11.4, floor + 0.7, 12.8, 0.5)
    c.path([(16.6, floor + 0.7), (18.2, floor), (25.4, floor), (27.0, floor + 0.7)], width=0.9)
    c.path([(18.9, floor + 0.05), (20.5, floor + 1.0), (21.8, floor + 1.35), (23.2, floor + 1.0), (24.7, floor + 0.05)],
           closed=True, smooth=False, width=0.7, fill="white")
    names(c, 9.5, LOW, "10.0 g of acid in", "100 g of water")
    names(c, 21.8, LOW, "8.00 g of soda", "on a folded paper")
    vessel(c, 40.0, floor, CUP, 99, WATER)
    stick(c, 41.9, floor + 0.7, 12.8, 0.5)
    vessel(c, 53.0, floor, SMALL, 12, HEAT_OUT)
    names(c, 40.0, LOW, "100 g of", "peroxide")
    names(c, 53.0, LOW, "3 g of yeast in", "10 g of water")
    for x in (16.6, 47.4):
        c.arrow((x + 2.4, floor + 7.2), (x - 1.6, floor + 11.2), color="muted", width=1.0)

"""P2, Chapter 7, fig:cat-lab-setup. All things of the yeast lab at home, on one scale, with their amounts."""

from _p2_07 import PEROXIDE, RED, YEAST

from chb.figlib import BACK, FILL, FULL, figure, glass, tint

WATER, BOTTLE, CLOUD = "#2F6DB5", "#8A5A2B", "#6B7280"
UP, LOW = 23.4, 4.6                                    # the floors of the two rows, in cm: the drawing has one scale
CUPS = (("A", 5, 15), ("B", 10, 10), ("C", 20, 0), ("D", 0, 0))   # g of stock and g of water
assert sum(y for _, y, _ in CUPS) + 5 + 20 + 5 <= 80 and all(y + w == 20 for _, y, w in CUPS[:3])
TALL = [(0, 0), (3.5, 0), (3.5, 13)]                   # a cup of half a litre, 7 cm wide
SMALL = [(0, 0), (2.2, 0), (2.8, 5)]


def vessel(c, x, y, outline, liquid=0.0, colour=WATER):
    """An open cup with the outline [(radius, height), ...] in cm and its liquid in mL, on the floor y."""
    ring = [(x - r, y + z) for r, z in reversed(outline)] + [(x + r, y + z) for r, z in outline]
    c.path(ring, closed=True, color=None, fill="white", layer=FILL)
    if liquid:
        glass.pour(c, outline, (x, y), glass.level(outline, liquid), colour)
    c.path(ring, width=0.9)


def names(c, x, y, *lines):
    for i, line in enumerate(lines):
        c.text((x, y - 1.5 - 1.75 * i), line, pos="center")


@figure("p2-07-lab-setup", size=(FULL, 3.55), kind="apparatus",
        alt="A drawing of the things for the yeast lab. Upper row: a brown bottle with 3 percent peroxide, a bag of dry yeast, "
            "safety glasses, an open jar with the stock, yeast in water, a bag of starch, a pocket scale with a tall and a small cup, "
            "and a stopwatch. Lower row: four open cups, A to D, each 7 centimetres wide and 13 high, with 20 grams of peroxide and a line "
            "for the foam. Beside each stands a small cup with 20 grams of yeast and water, at D starch and water, and at the end a ruler.")
def lab_setup(c):
    for y in (UP, LOW):
        c.segment((0, y), (70, y), color="muted", width=0.8, layer=BACK)
    # what you need
    x, r, h = 4.5, 2.9, 12.0
    c.path([(x - r, UP), (x + r, UP), (x + r, UP + 0.68 * h), (x + 0.45 * r, UP + 0.82 * h), (x - 0.45 * r, UP + 0.82 * h),
            (x - r, UP + 0.68 * h)], closed=True, width=0.9, fill=tint(BOTTLE, 0.45))
    c.path([(x - 0.55 * r, UP + 0.82 * h), (x + 0.55 * r, UP + 0.82 * h), (x + 0.55 * r, UP + h), (x - 0.55 * r, UP + h)],
           closed=True, width=0.7, fill="muted")
    names(c, x, UP, "peroxide", "3 \\%")
    c.path([(11, UP), (16, UP), (16, UP + 6.5), (11, UP + 6.5)], closed=True, width=0.9, fill=tint(YEAST, 0.72))
    c.segment((11, UP + 5.6), (16, UP + 5.6), width=0.5)
    names(c, 13.5, UP, "dry yeast", "4 g")
    for q in (21.0, 26.0):
        c.rounded_rect(q - 2.2, UP + 0.4, q + 2.2, UP + 3.6, 1.1, width=1.0, fill=tint(WATER, 0.9))
    c.segment((23.2, UP + 2.4), (23.8, UP + 2.4), width=1.2)
    for a, b in ((18.8, 18.0), (28.2, 29.0)):
        c.segment((a, UP + 2.6), (b, UP + 2.2), width=1.2)
    names(c, 23.5, UP, "safety glasses", "for everybody")
    vessel(c, 34.5, UP, [(0, 0), (2.8, 0), (2.8, 8)], 80, YEAST)
    names(c, 34.5, UP, "stock: yeast", "in water")
    c.path([(44, UP), (49, UP), (49, UP + 6.5), (44, UP + 6.5)], closed=True, width=0.9, fill=tint(CLOUD, 0.9))
    c.segment((44, UP + 5.6), (49, UP + 5.6), width=0.5)
    names(c, 46.5, UP, "dry starch", "0.5 g")
    c.path([(56.5, UP), (69.5, UP), (69.5, UP + 1.5), (56.5, UP + 1.5)], closed=True, width=0.9, fill="light")
    c.segment((57, UP + 1.8), (69, UP + 1.8), width=1.6, color="muted")
    vessel(c, 60.8, UP + 1.9, TALL, 20, PEROXIDE)
    vessel(c, 67.4, UP + 1.9, [(0, 0), (1.9, 0), (2.4, 5)], 20, YEAST)
    names(c, 63, UP, "pocket scale", "both cups together")
    # the four cups
    for i, (name, yeast, water) in enumerate(CUPS):
        x = 4.2 + 15.6 * i
        vessel(c, x, LOW, TALL, 20, PEROXIDE)
        mark = LOW + glass.level(TALL, 40) + 1.0
        c.segment((x - 3.5, mark), (x - 1.6, mark), color=RED, width=1.4)
        c.text((x, LOW + 9.5), name, pos="center")
        vessel(c, x + 7.0, LOW, SMALL, 20, YEAST if name != "D" else CLOUD)
        if name == "D":
            names(c, x + 3.0, LOW, "starch 0.5 g", "water 20 g")
        else:
            names(c, x + 3.0, LOW, f"stock {yeast} g", f"water {water} g" if water else "no water")
    c.path([(66.0, LOW), (68.4, LOW), (68.4, LOW + 13.5), (66.0, LOW + 13.5)], closed=True, width=0.8, fill=tint(YEAST, 0.86))
    for i in range(1, 14):
        c.segment((66.0, LOW + i), (66.0 + (1.2 if i % 5 == 0 else 0.7), LOW + i), width=0.5)
    names(c, 67.2, LOW, "ruler")

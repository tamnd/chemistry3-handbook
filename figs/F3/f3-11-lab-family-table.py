"""F3, Chapter 11, fig:man-lab-family-table. The labelled bottle, the vessels of the five ways, and the scale."""

from _f3_11 import IN, OUT, tint

from chb.figlib import FULL, figure

WATER = tint(IN, 0.72)


def box(c, x0, y0, x1, y1, fill="white", width=0.9):
    c.polygon([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], fill=fill, color="ink", width=width)


@figure("f3-11-lab-family-table", size=(FULL, 2.7), kind="drawing",
        alt="Above: a large bottle with a label that says salt water, do not drink, beside a kitchen scale with a plastic cup on it. Below, in a "
            "row: a measuring jug, a tablespoon, a small bottle that is full to the brim, a box with a ruler, and a small medicine cup.")
def lab_family_table(c):
    # the bottle of the sender
    c.polygon([(1.0, 1.75), (2.0, 1.75), (2.0, 2.95), (1.65, 3.2), (1.35, 3.2), (1.0, 2.95)], fill=WATER, color="ink", width=1.0)
    box(c, 1.32, 3.2, 1.68, 3.36, fill=OUT)
    box(c, 0.86, 2.0, 2.14, 2.62)
    c.text((1.5, 2.42), "salt water", pos="center", size="footnotesize")
    c.text((1.5, 2.18), "do not drink", pos="center", size="footnotesize", color=OUT)
    # the scale with a cup
    box(c, 3.7, 1.75, 5.5, 2.05, fill=tint("ink", 0.85))
    box(c, 4.25, 1.81, 4.95, 1.99)
    c.text((4.6, 1.9), "103.1 g", pos="center", size="footnotesize")
    box(c, 3.95, 2.05, 5.25, 2.12, fill=tint("ink", 0.6))
    c.polygon([(4.28, 2.12), (4.92, 2.12), (4.97, 2.5), (4.23, 2.5)], fill=WATER, color=WATER, width=0.2)
    c.path([(4.18, 2.85), (4.28, 2.12), (4.92, 2.12), (5.02, 2.85)], width=1.0)
    c.text((5.6, 1.9), "one scale for all", pos="right", gap=3, size="footnotesize")
    xs = (0.55, 1.9, 3.15, 4.5, 5.95)
    # way 1: a jug with lines
    x = xs[0]
    c.polygon([(x - 0.33, 0.1), (x + 0.33, 0.1), (x + 0.36, 0.55), (x - 0.36, 0.55)], fill=WATER, color=WATER, width=0.2)
    c.path([(x - 0.42, 1.0), (x - 0.33, 0.1), (x + 0.33, 0.1), (x + 0.4, 1.0)], width=1.0)
    c.path([(x + 0.38, 0.85), (x + 0.58, 0.8), (x + 0.55, 0.42), (x + 0.36, 0.4)], width=1.0)
    for k in range(4):
        c.segment((x - 0.36, 0.3 + 0.17 * k), (x - 0.18, 0.3 + 0.17 * k), width=0.6)
    # way 2: a level spoon, from the side
    x = xs[1]
    c.path([(x - 0.42, 0.45), (x - 0.38, 0.28), (x - 0.22, 0.18), (x - 0.06, 0.28), (x - 0.02, 0.45)], closed=True, fill=WATER, width=1.0)
    c.segment((x - 0.02, 0.45), (x + 0.5, 0.52), width=2.2)
    # way 3: a small bottle, full to the brim
    x = xs[2]
    c.path([(x - 0.23, 0.1), (x + 0.23, 0.1), (x + 0.23, 0.66), (x + 0.11, 0.8), (x + 0.11, 0.95), (x - 0.11, 0.95), (x - 0.11, 0.8), (x - 0.23, 0.66)],
           closed=True, fill=WATER, width=1.0)
    # way 4: a box and a ruler
    x = xs[3]
    box(c, x - 0.45, 0.1, x + 0.3, 0.42, fill=WATER, width=0.2)
    c.path([(x - 0.45, 0.7), (x - 0.45, 0.1), (x + 0.3, 0.1), (x + 0.3, 0.7)], width=1.0)
    box(c, x + 0.36, 0.1, x + 0.52, 1.0, fill=tint("#8A5A00", 0.75), width=0.6)
    for k in range(9):
        c.segment((x + 0.36, 0.1 + 0.1 * k), (x + (0.46 if k % 5 == 0 else 0.42), 0.1 + 0.1 * k), width=0.5)
    # way 5: a medicine cup
    x = xs[4]
    c.polygon([(x - 0.17, 0.1), (x + 0.17, 0.1), (x + 0.22, 0.42), (x - 0.22, 0.42)], fill=WATER, color=WATER, width=0.2)
    c.path([(x - 0.27, 0.62), (x - 0.17, 0.1), (x + 0.17, 0.1), (x + 0.27, 0.62)], width=1.0)
    c.segment((x - 0.22, 0.42), (x - 0.1, 0.42), width=0.6)
    for k, name in enumerate(("jug", "level spoon", "full bottle", "box and ruler", "medicine cup")):
        c.text((xs[k], -0.1), f"{k + 1}", pos="center", color=IN)
        c.text((xs[k], -0.33), name, pos="center", size="footnotesize")

"""A1, Chapter 8, fig:rdx-metals. Five metals and three ways to count them."""

from _a1_08 import ANALYTE, STRUT, W, cross, page, table, tint

from chb.figlib import FULL, figure

H = 2.75
# 1: a usual way, 0: a way that fails, None: a way that few people take
ROWS = (("silver", (0, None, 1), "chloride takes it down"), ("copper", (1, 1, None), "it makes iodine"), ("iron", (1, 1, 1), "all three are open"),
        ("calcium", (1, None, 1), "a claw holds it"), ("magnesium", (1, 0, 1), "no electron to trade"))


@figure("a1-08-silver-copper-iron-table", size=(FULL, H), aspect="auto", kind="drawing",
        alt="A table of five metals with three ways. Silver: claw fails, solid is usual. Copper: claw and electrons are usual. Iron: claw, electrons and solid are usual. "
            "Calcium: claw and solid are usual. Magnesium: claw and solid are usual, electrons fail. The other fields are empty.")
def metals(c):
    page(c, FULL, H)
    mid, ys = table(c, (0.1, 2.4, 4.5, 6.8, 8.9, W - 0.1), 6.85, ("metal", "claw", "electrons", "solid", "a word on it"), 5, high=1.2)
    for y, (name, ways, word) in zip(ys, ROWS, strict=True):
        c.text((mid[0], y), STRUT + name)
        for x, way in zip(mid[1:4], ways, strict=True):
            c.rounded_rect(x - 0.6, y - 0.32, x + 0.6, y + 0.32, 0.08, color=ANALYTE if way else "muted", width=1.1 if way else 0.7, fill=tint(ANALYTE, 0.45) if way else "white")
            if way == 0:
                cross(c, x, y)
        c.text((mid[4], y), STRUT + word, color="mutedtext")

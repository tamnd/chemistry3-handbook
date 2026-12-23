"""A1, How to use this book, fig:a1-find-the-lie. A page of a notebook with one false step, and three questions that find it."""

from _a1_00 import ANALYTE, PRODUCT, STRUT, W, page, tint

from chb.figlib import FULL, figure

DISH, WET, DRY = 21.40, 31.40, 30.90
LOST = round(WET - DRY, 2)
assert LOST == 0.50 and round(100 * LOST / WET, 1) == 1.6 and round(100 * LOST / (WET - DISH), 1) == 5.0
LINES = ("\\textbf{Water in cocoa powder}", "Empty dish: \\quad 21.40 g", "Dish with cocoa: \\quad 31.40 g", "After the oven, mass constant: \\quad 30.90 g", "Lost: \\quad 0.50 g",
         "Water: \\quad 0.50 / 31.40 = 1.6\\,\\%", "A second dish gave 1.6\\,\\% too. Good.")
ASK = (("What do I expect?", "The right size, before the sum."), ("What fits what?", "Do each sum again, line by line."), ("Which step comes first?", "Later numbers carry its fault."))


@figure("a1-00-find-the-lie", size=(FULL, 1.95), aspect="auto", kind="drawing",
        alt="On the left a page of a notebook. Water in cocoa powder. Empty dish: 21.40 g. Dish with cocoa: 31.40 g. After the oven, mass constant: 30.90 g. Lost: 0.50 g. Water: 0.50 divided by 31.40 is 1.6 percent. "
            "A second dish gave 1.6 percent too. Good. On the right three questions: What do I expect? What fits what? Which step comes first?")
def lie(c):
    page(c, FULL, 1.95)
    c.polygon([(0.1, 0.08), (7.5, 0.08), (7.5, 4.85), (0.1, 4.85)], fill="#FFFEF7", color="muted", width=0.9)
    for i in range(7):
        c.segment((0.95, 0.56 + 0.61 * i), (7.3, 0.56 + 0.61 * i), color="#D6E4F0", width=0.7)
        c.circle((0.42, 0.56 + 0.61 * i), 0.1, n=18, fill="white", color="muted", width=0.7)
    c.segment((0.8, 0.08), (0.8, 4.85), color="#F0B6B6", width=0.8)
    for k, t in enumerate(LINES):
        c.text((1.0, 4.45 - 0.61 * k), STRUT + t, pos="right", color="ink" if k != 6 else ANALYTE)
    for k, (a, b) in enumerate(ASK):
        y = 4.05 - 1.55 * k
        c.rounded_rect(8.0, y - 0.65, W - 0.1, y + 0.65, 0.12, fill=tint(PRODUCT, 0.92), color=PRODUCT, width=0.8)
        c.text((8.2, y + 0.26), STRUT + rf"\textbf{{{k + 1}  {a}}}", pos="right", color=PRODUCT)
        c.text((8.2, y - 0.26), STRUT + b, pos="right", size="footnotesize")

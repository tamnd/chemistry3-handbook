"""F6, Chapter 2, fig:alc-lab-hang. The set of lab:alc-hang-the-coin."""

from _f6_02 import FULL, GREY, WOOD, coin, figure, glass, page, say, scale, tint


@figure("f6-02-lab-hang-the-coin", size=(FULL, 2.75), aspect="auto", kind="drawing",
        alt="A plastic cup with water stands on a pocket scale between two stacks of books. A pencil lies on the books, over the cup. A coin hangs from the pencil on wool yarn, in the water, and touches neither the bottom nor "
            "the wall. The scale shows 0.56 g.")
def lab(c):
    page(c, FULL, 2.75)
    c.segment((0.6, 0.3), (9.4, 0.3), color=WOOD, width=2.4)
    for x0 in (0.9, 6.9):
        for k, col in enumerate(("#8AA4C8", "#C89A8A", "#9DBB9A", "#C9B97E", "#A99BC4")):
            d = 0.12 * ((k * 3) % 4)
            c.polygon([(x0 + d, 0.38 + 0.94 * k), (x0 + 2.0 + d, 0.38 + 0.94 * k), (x0 + 2.0 + d, 1.28 + 0.94 * k), (x0 + d, 1.28 + 0.94 * k)], color=GREY,
                      fill=tint(col, 0.35), width=0.8)
    top = scale(c, 5.05, 0.38, "0.56 g", 2.7, 0.85)
    glass(c, 5.05, top + 0.08, 2.1, 2.7, 2.05)
    y = 5.2
    c.polygon([(2.2, y), (8.0, y), (8.0, y + 0.2), (2.2, y + 0.2)], color="#8A6A12", fill="#F3D27A", width=0.8)
    c.polygon([(8.0, y), (8.35, y + 0.1), (8.0, y + 0.2)], color="#8A6A12", fill="#E9D8C0", width=0.8)
    c.segment((5.05, y), (5.05, 3.0), color="#B45309", width=1.3)
    coin(c, 5.0, 2.55, 0.48)
    x = 10.0
    for q, yy, words in (((7.6, y + 0.1), 6.1, ["the pencil lies", "on the books"]), ((5.08, 4.4), 4.6, ["wool yarn"]), ((5.3, 2.6), 3.2, ["the coin touches", "nothing"]),
                         ((6.35, 0.95), 1.45, ["the scale carries", "only the cup"])):
        c.segment((x - 0.15, yy - (0.2 if len(words) > 1 else 0)), q, color=GREY, width=0.8)
        c.circle(q, 0.05, color=GREY, fill=GREY, width=0.3)
        say(c, x, yy, words, pos="right")

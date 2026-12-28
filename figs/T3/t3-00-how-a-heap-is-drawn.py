"""T3, How to use this book, fig:t3-how-a-heap-is-drawn. Box, line and heap in three steps."""

from _t3 import ENERGY, GONE, GREY, LINE, MASS, ROUND, arrow, block, dotted_box, heap, page, ruler, says, tint, words

from chb.figlib import figure

IN, OUT, ONE = 3.0, 1.0, 0.25
WASTE = IN - OUT
W, H, Y = 1.7, 1.0, 5.3


def box(c, x, line=True):
    c.rounded_rect(x - W / 2, Y - H / 2, x + W / 2, Y + H / 2, 0.12, color="ink", width=1.1, fill=tint(GREY, 0.92))
    words(c, x, Y, "a batch")
    if line:
        dotted_box(c, x - W / 2 - 0.2, Y - H / 2 - 0.2, x + W / 2 + 0.2, Y + H / 2 + 0.2)


@figure("t3-00-how-a-heap-is-drawn", size=(5.3, 3.45), kind="drawing",
        alt="Three steps. First, a box with the words a batch and a dotted line round it. Second, the arrows: 3.0 kilograms in from the left, product out to the right, heat as a wavy arrow from above, solvent that goes round again, and waste that leaves for good at the bottom. Third, squares of a quarter of a kilogram: four for the product and eight in the heap.")
def steps(c):
    page(c, 5.3, 3.45)
    for x0, x1, n, t in ((0.1, 3.3, 1, "box and line"), (3.5, 8.6, 2, "all that crosses"), (8.8, 13.36, 3, "the squares")):
        c.rounded_rect(x0, 1.0, x1, 8.6, 0.15, color=GREY, width=0.8)
        c.circle((x0 + 0.4, 8.2), 0.22, fill=MASS, color="white", width=0.5)
        c.text((x0 + 0.4, 8.2), rf"\textbf{{{n}}}", size="tiny", color="white", gap=0)
        words(c, x0 + 0.75, 8.2, t, pos="right", gap=0)
    box(c, 1.7)
    words(c, 1.7, 6.75, "for 1 kg of product")
    words(c, 1.7, 3.95, "the dotted line", colour=LINE)
    words(c, 1.7, 2.9, ["What is inside", "is ours to count."], colour="mutedtext")

    x = 6.0
    box(c, x)
    arrow(c, [(3.9, Y), (x - W / 2, Y)])
    words(c, 4.25, Y + 0.32, "3.0 kg", colour=MASS)
    arrow(c, [(x + W / 2, Y), (8.2, Y)])
    words(c, 7.75, Y + 0.32, "product", colour=MASS)
    arrow(c, [(x - 0.45, 7.45), (x - 0.45, Y + H / 2)], "energy")
    words(c, x - 0.65, 7.05, "heat", pos="left", colour=ENERGY)
    t = 6.6
    arrow(c, [(x + W / 2 - 0.2, Y + H / 2), (x + W / 2 - 0.2, t), (x + 0.05, t), (x + 0.05, Y + H / 2)], "round")
    words(c, x + 0.15, t + 0.32, "solvent, again", pos="right", colour=ROUND, gap=0)
    arrow(c, [(x, Y - H / 2), (x, 3.3)], "gone")
    words(c, x, 2.75, ["what leaves", "for good"], colour=GONE)

    x, a = 10.6, 0.36
    box(c, x)
    arrow(c, [(8.95, Y), (x - W / 2, Y)])
    arrow(c, [(x + W / 2, Y), (12.1, Y)])
    right, top = block(c, 12.2, Y - a, OUT, ONE, a, 2)
    words(c, (12.2 + right) / 2, top + 0.3, "1.0 kg", colour=MASS)
    arrow(c, [(x, Y - H / 2), (x, 3.75)], "gone")
    left, rr, _ = heap(c, x, 2.35, WASTE, ONE, a, 4)
    words(c, rr + 0.25, 2.9, "2.0 kg", pos="right", colour=GONE)
    words(c, x, 1.75, "E = 2.0, all counted")
    words(c, x, 6.75, "for 1 kg of product")
    ruler(c, 0.2, 0.25, "0.25 kg", 0.3)
    says(c, 13.2, 0.4, "invented")

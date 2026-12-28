"""T3, Introduction, fig:t3-three-lines. Three dotted lines round one molecule: the plant, the use, the whole life."""

from _t3 import GONE, MASS, arrow, box, dotted_box, page, words

from chb.figlib import figure


def chapters(c, x, y, numbers):
    for i, n in enumerate(numbers):
        c.circle((x + 0.48 * i, y), 0.2, fill=MASS, color="white", width=0.5)
        c.text((x + 0.48 * i, y), rf"\textbf{{{n}}}", size="tiny", color="white", gap=0)


@figure("t3-00-three-lines", size=(5.3, 3.4), kind="drawing",
        alt="Three dotted boxes, one inside the other. The inner one holds the plant, with Chapters 1 to 6. The next one adds the use, the drain and the river, and the cell, with Chapters 7 to 9. The outer one adds the well and the field, the power station and the lorry on the left, and the bin on the right, with Chapters 10 to 12. Arrows of mass lead from the well through the plant and the use to the bin.")
def lines(c):
    page(c, 5.3, 3.4)
    dotted_box(c, 0.1, 0.15, 13.36, 8.5, 0.35)
    dotted_box(c, 3.1, 0.95, 10.95, 7.35, 0.3)
    dotted_box(c, 3.45, 1.7, 6.7, 6.2)
    words(c, 0.4, 7.95, "the whole life", pos="right", gap=0)
    chapters(c, 3.35, 7.95, (10, 11, 12))
    words(c, 6.65, 6.8, "after the sale", pos="right", gap=0)
    chapters(c, 9.3, 6.8, (7, 8, 9))
    words(c, 3.7, 5.65, "the plant", pos="right", gap=0)
    chapters(c, 3.85, 5.05, (1, 2, 3, 4, 5, 6))
    p = box(c, 5.07, 3.75, 2.5, 1.0, ["make it,", "dry it"], MASS, True)
    field = box(c, 1.55, 5.4, 2.3, 0.9, ["well or field"])
    power = box(c, 1.55, 3.75, 2.3, 0.9, ["power station"])
    lorry = box(c, 1.55, 2.1, 2.3, 0.9, ["lorry, ship"])
    use = box(c, 8.85, 5.2, 2.9, 0.9, ["use, wash, use"], MASS)
    river = box(c, 8.85, 3.6, 2.9, 0.9, ["drain and river"], MASS)
    cell = box(c, 8.85, 2.0, 2.9, 0.9, ["fish and people"], MASS)
    bin_ = box(c, 12.2, 3.6, 1.8, 1.3, ["bin, fire,", "used", "again"], line=0.38)
    for b in (field, power, lorry):
        arrow(c, [(b[0] + b[2] / 2 + 0.05, b[1]), (p[0] - p[2] / 2 - 0.05, p[1] + (b[1] - p[1]) * 0.2)], "energy" if b is power else "mass")
    arrow(c, [(p[0] + p[2] / 2 + 0.05, p[1] + 0.2), (use[0] - use[2] / 2 - 0.05, use[1] - 0.15)])
    for a, b in ((use, river), (river, cell)):
        arrow(c, [(a[0], a[1] - a[3] / 2 - 0.04), (b[0], b[1] + b[3] / 2 + 0.04)])
    arrow(c, [(use[0] + use[2] / 2 + 0.05, use[1]), (12.2, use[1]), (12.2, bin_[1] + bin_[3] / 2 + 0.05)])
    arrow(c, [(p[0], p[1] - 0.55), (p[0], 2.6)], "gone")
    words(c, p[0], 2.15, "the heap", colour=GONE)

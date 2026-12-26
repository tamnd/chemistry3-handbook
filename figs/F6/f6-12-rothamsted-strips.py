"""F6, Chapter 12, fig:brd-rothamsted. Four yields of an acre: two of one field, one of the world, one that Crookes wanted."""

from _f6_12 import FULL, GREY, SOFT, SOURCE, WHEAT, figure, page, rect, say, tint

ROWS = (("Rothamsted, no manure", 11.9, WHEAT, "solid"), ("the world, average year", 12.7, SOURCE, "solid"), ("what he wanted", 20.0, SOURCE, "dashed"), ("Rothamsted, saltpetre", 36.4, WHEAT, "solid"))


@figure("f6-12-rothamsted-strips", size=(0.85 * FULL, 1.85), aspect="auto", kind="graph",
        alt="Four bars of bushels from an acre: Rothamsted without manure 11.9, the average of the world 12.7, what Crookes wanted 20 with a dashed edge, Rothamsted with saltpetre 36.4.")
def strips(c):
    page(c, 0.85 * FULL, 1.85)
    x0, k = 4.1, 6.6 / 45
    for v in range(0, 41, 10):
        c.segment((x0 + k * v, 0.85), (x0 + k * v, 4.5), color=SOFT, width=0.7)
        say(c, x0 + k * v, 0.55, str(v), color=GREY)
    for j, (name, v, colour, dash) in enumerate(ROWS):
        y = 4.05 - 0.88 * j
        rect(c, x0, y - 0.3, x0 + k * v, y + 0.3, colour, "white" if dash == "dashed" else tint(colour, 0.45), 1.2, dash=dash)
        say(c, x0 - 0.2, y, name, pos="left", size="small")
        say(c, x0 + k * v + 0.15, y, f"{v:g}", pos="right", color=colour, size="small")
    say(c, x0 + 3.2, 0.15, "bushels from an acre, in a year", color=GREY)

"""F2, Chapter 9, fig:tlc-salt-in-the-water. The same colours in water and in salt water, a drawn example."""

from _f2_09 import BLUE, FRONT, HIGH, LOW, YELLOW, page, strip

from chb.figlib import WIDE, figure


@figure("f2-09-salt-in-the-water", size=(WIDE, 2.3), kind="apparatus",
        alt="Two strips with the front at the same height. In water the yellow spot is low and the blue one high. In salt water the yellow spot is higher and the blue one lower than before.")
def salt_in_the_water(c):
    page(c, WIDE, 2.3)
    k = 0.058
    for i, x in enumerate((2.3, 6.9)):
        ways = ((LOW, HIGH), (20, 31))[i]
        p = strip(c, (x, 0.75), k, w=26, h=82, start=16, front=FRONT, spots=[(13, ways[0], YELLOW, 3.6), (13, ways[1], BLUE, 3.6)])
        for y, w in zip(ways, ("yellow", "blue"), strict=True):
            c.text((p(27, 0)[0], p(0, y)[1]), w, pos="right", gap=0, size="footnotesize")
        c.text((p(27, 0)[0], p(0, FRONT)[1]), "front", pos="right", gap=0, size="footnotesize")
        c.text((x + 13 * k, 0.3), ("water", "water with salt")[i], gap=0)

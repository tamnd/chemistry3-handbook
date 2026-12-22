"""F2, Chapter 9, fig:tlc-line-under-water. What happens to a spot that hangs in the water."""

from _f2_09 import GREEN, glass, oval, page, spot, strip, tint

from chb.figlib import WIDE, figure


@figure("f2-09-line-under-water", size=(WIDE, 2.4), kind="apparatus",
        alt="Two glasses with a strip. In the first the water is below the pencil line, and the green spot is whole. In the second the water stands above the line, the spot is pale, "
            "and a green cloud spreads in the water.")
def line_under_water(c):
    page(c, WIDE, 2.4)
    k = 0.06
    for i, x in enumerate((2.9, 8.0)):
        glass(c, x, 0.75, 2.8, 4.7, water=(0.8, 2.3)[i])
        if i:
            for j in range(6):          # the colour that has gone into the water is darkest near the strip
                w = 1.32 - 0.13 * j
                oval(c, (x, 1.85 - 0.05 * j), w, 0.92 - 0.1 * j, color=None, fill=tint(GREEN, 0.74 - 0.045 * j))
        p = strip(c, (x - 10 * k, 1.05), k, h=78, start=18, front=-4 if i == 0 else 40, spots=[], mark=False)
        spot(c, p(10, 0), GREEN, 3.2 * k, faint=0.0 if i == 0 else 0.7)
        c.segment((x - 1.75, 1.05 + 74 * k), (x + 1.75, 1.05 + 74 * k), color="#9A6B3F", width=3.0)
        c.text((x, 0.3), ("(a) line above the water", "(b) line under the water")[i], gap=0)

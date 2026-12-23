"""S2, Chapter 4, fig:boa-ten-and-eleven. Ten spoons of water and eleven spoons of ice."""

from _s2 import WATER, WATER_EDGE, Art, oval, page, tube
from _s2_04 import ICE_LINE

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("s2-04-ten-and-eleven", size=(FULL, 2.2), kind="drawing",
        alt="Two rows of equal spoons, seen from the top. The first row has ten spoons with blue water. The second row has eleven spoons with "
            "white ice.")
def ten_and_eleven(c):
    page(c, FULL, 2.2)
    a = Art(c)
    for row, n, fill, line in ((0, 10, WATER, WATER_EDGE), (1, 11, "#FFFFFF", ICE_LINE)):
        for k in range(n):
            x, y = 0.68 + 1.21 * k, 4.75 - 2.75 * row
            a.shape(tube([(x, y - 0.4), (x, y - 1.75)], 0.17, 0.24), "#BFC8D2", "#46505C", 1.2)
            a.shape(oval((x, y), 0.46, 0.62), "#BFC8D2", "#46505C", 1.3)
            a.shape(oval((x, y), 0.36, 0.5), fill, line, 1.2)
            if row:
                a.stroke([(x - 0.12, y + 0.22), (x + 0.02, y), (x - 0.06, y - 0.2)], ICE_LINE, 1.2)
            else:
                a.stroke([(x - 0.16, y + 0.12), (x - 0.02, y + 0.28)], "#FFFFFF", 2.0)

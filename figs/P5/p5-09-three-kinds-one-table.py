"""P5, Chapter 9, fig:cfl-kinds. Four kinds of jumps in one table."""

from _p5_09 import FULL, JUMP, MARK, figure, page, tint
from _rows_09 import lobe, row
from _shapes_09 import table

H = 3.2


@figure("p5-09-three-kinds-one-table", size=(FULL, H), kind="drawing",
        alt="A table with four kinds of jumps. A row of double bonds, pi to pi-star: from the ultraviolet to the red, strength above 10,000, because nothing stands in the way. A lone pair, n to pi-star: ultraviolet to violet, strength 10 to 100, because the clouds stand across each other. Two d clouds: visible, strength below 100, because the signs on both sides are the same. Charge transfer: ultraviolet and visible, strength 1000 to some ten thousand, because the charge moves by one bond.")
def draw(c):
    page(c, FULL, H)
    rows = [["", "the jump", "place of the band", ["height ε,", "L/(mol cm)"], "why"],
            [None, ["row of double", "bonds, π to π*"], ["ultraviolet to red,", "with the length"], ["above", "10,000"], ["the charge swings", "along the row"]],
            [None, ["lone pair,", "n to π*"], ["mostly", "ultraviolet"], "10 to 100", ["the clouds stand", "across each other"]],
            [None, ["one d cloud", "to another"], "often visible", ["below", "100"], ["same sign on", "both sides"]],
            [None, "charge transfer", ["ultraviolet", "or visible"], ["1000 to some", "ten thousand"], ["the charge moves", "by one bond"]]]
    mid = table(c, 0.35, 7.85, [1.75, 2.75, 3.1, 2.35, 2.85], [0.95, 1.55, 1.55, 1.55, 1.55], rows)
    x, y = mid[1][0]
    row(c, x - 0.62, y, (2, 1, 2), 0.38, 0.46)
    x, y = mid[2][0]
    lobe(c, x - 0.1, y, 25, 0.62, 0.2, sign=False)
    lobe(c, x - 0.1, y, 205, 0.62, 0.2, sign=False, plus=False)
    lobe(c, x - 0.1, y, 90, 0.6, 0.22, sign=False, plus=False)
    lobe(c, x - 0.1, y, 270, 0.6, 0.22, sign=False)
    x, y = mid[3][0]
    for d in (0, 90, 180, 270):
        lobe(c, x, y, d, 0.62, 0.22, plus=d % 180 == 0, sign=False)
    c.circle((x, y), 0.09, color="ink", width=0.4, fill="ink", layer=MARK)
    x, y = mid[4][0]
    for a in (-0.42, 0.42):
        c.circle((x + a, y), 0.3, color=JUMP, width=0.9, fill=tint(JUMP, 0.75))
    c.arrow((x + 0.32, y), (x - 0.35, y), color="ink", width=1.3)

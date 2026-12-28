"""M3, Chapter 5, fig:idx-check-map. Five invented solids on paper with powers of ten, and two lines."""

from _propmap import FULL, LOAD, MARK, figure, guide, note, page, paper, say


@figure("m3-05-check-read-the-map", size=(FULL, 3.0), kind="graph",
        alt="A map from 0.1 to 10 grams per cubic centimetre and from 1 to 1000 gigapascals with five open rings. V at 0.5 and 10, W at 1 and 40, X at 2 and 40, Y at 5 and 100, Z at 5 and 250. A line of slope 2 passes through V and W. A line of slope 1 passes through X and Y.")
def check(c):
    page(c, FULL, 3.0)
    at = paper(c, (1.7, 1.3, 12.0, 6.7), (0.1, 10), (1, 1000), "density in g/cm³", "modulus in GPa")
    guide(c, at, 2, (1, 40), LOAD, 1.4)
    guide(c, at, 1, (2, 40), LOAD, 1.4, dash="dashed")
    for k, x, y, side in (("V", 0.5, 10, "above"), ("W", 1, 40, "left"), ("X", 2, 40, "below"), ("Y", 5, 100, "below"), ("Z", 5, 250, "right")):
        c.circle(at(x, y), 0.1, color="ink", width=1.4, fill="white", layer=MARK)
        c.text(at(x, y), r"\strut " + k, pos=side, gap=5)
    say(c, at(4.6, 800)[0] - 0.25, at(4.6, 800)[1], "slope 2", pos="left", color=LOAD)
    say(c, at(0.115, 4.4)[0], at(0.115, 4.4)[1], "slope 1", pos="right", color=LOAD)
    note(c, 13.3, 0.3, "invented")

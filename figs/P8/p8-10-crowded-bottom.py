"""P8, Chapter 10, fig:stl-crowded-bottom. A crowd of hard balls under its weight."""

import math

from _p8_10 import BLUE, ORANGE, STRUT, Paper, dot, page, rows, says, words

from chb.figlib import figure


@figure("p8-10-crowded-bottom", size=(5.3, 3.2), kind="graph", aspect="auto",
     alt="The number of balls in a layer against the height in diameters, on a vertical scale with steps of ten. From the floor to a height of about 25 the dots stay near one ball in a layer. Above it they turn down and come onto a straight line, the simple law, which would go far above one near the floor.")
def crowded_bottom(c):
    page(c, 5.3, 3.2)
    p = Paper(c, (1.9, 12.9), (1.5, 7.0), (0, 40), (1e-3, 30), ylog=True)
    p.bottom([0, 10, 20, 30, 40], "height, in diameters of a ball", grid=True)
    p.left([0.001, 0.01, 0.1, 1, 10], "balls in a box of one diameter", ["0.001", "0.01", "0.1", "1", "10"], grid=True)
    part = {}
    for r in rows("P8/hard-ball-sediment/extract/profiles.csv"):
        if r["gravity"] == "1.0" and r["method"] == "MC":
            part.setdefault(int(float(r["height"])), []).append(float(r["number_density"]))
    mean = {z: sum(v) / len(v) for z, v in part.items()}
    assert [round(mean[z], 3) for z in (28, 33, 36)] == [0.501, 0.1, 0.003]
    thin = [z for z in (34, 35, 36)]
    top = sum(math.log(mean[z]) + z + 0.5 for z in thin) / len(thin)
    p.curve(lambda z: math.exp(top - z), top - math.log(30), min(40, top - math.log(1e-3)), color=ORANGE, width=1.8)
    for z, m in mean.items():
        if m > 1e-3:
            dot(c, p.at(z + 0.5, m), "dot", BLUE, 0.08)
    c.text((p.at(top - math.log(9), 1)[0] + 0.2, p.at(1, 9)[1]), STRUT + "simple law", pos="right", color=ORANGE, gap=0)
    words(c, p.at(12, 1)[0], p.at(1, 0.35)[1], "there is no more room", colour=BLUE)
    says(c, 13.2, 7.65, "simulated by others, open data")

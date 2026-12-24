"""P6, Chapter 3, fig:prt-oxygen. The heat capacity of oxygen above 7/2 R, measured and computed."""

import csv

from _p6_03 import FACTOR, FULL, MEASURED, graph, measured, page, two_states, words
from _p6_numbers import ROOT, THETA_V

from chb.figlib import figure

GAS = 1.98714                                              # cal/(mol K), the value of the paper


@figure("p6-03-oxygen-starts-to-shake", size=(FULL, 2.8), kind="graph",
        alt="The part of the heat capacity of oxygen above 7/2 R against the temperature from 200 to 400 K. Three "
            "measured points with short bars lie at 0.0088, 0.0423 and 0.0798 R. The computed line for a gap of "
            "2239 K climbs through or close to all three.")
def f(c):
    page(c, FULL, 2.8)
    f = graph(c, (1.9, 1.35, 10.0, 6.0), (200, 400), (0, 0.12), (200, 250, 300, 350, 400), (0, 0.05, 0.1), "temperature / K",
              "heat capacity above $\\tfrac72R$, in $R$")
    f.curve(lambda t: two_states(THETA_V["O2"] / t)[2], 200, 400, color=FACTOR, width=1.5)
    with open(ROOT / "data" / "P6" / "oxygen-heats-1947" / "extract" / "table-2.csv", encoding="utf-8") as g:
        rows = list(csv.DictReader(g))
    points = []
    for r, want, line in zip(rows, (0.0088, 0.0423, 0.0798), (0.0085, 0.0401, 0.0795)):
        t = float(r["t_C"]) + 273.15
        y = (float(r["cp0_meyers"]) + float(r["cp0_beattie_bridgeman"])) / 2 / GAS - 3.5
        assert abs(y - want) < 6e-5 and abs(two_states(THETA_V["O2"] / t)[2] - line) < 6e-5
        points.append(f(t, y))
        a, b = f(t, y - 0.0025), f(t, y + 0.0025)
        c.segment(a, b, color=MEASURED, width=1.0)
        for p in (a, b):
            c.segment(p - (0.09, 0), p + (0.09, 0), color=MEASURED, width=1.0)
    measured(c, points)
    measured(c, [(10.6, 4.4)])
    words(c, 10.8, 4.4, "measured", pos="right")
    c.segment((10.4, 3.7), (10.75, 3.7), color=FACTOR, width=1.5)
    words(c, 10.8, 3.7, "two states,", pos="right", color=FACTOR)
    words(c, 10.8, 3.2, "gap 2239 K", pos="right", color=FACTOR)

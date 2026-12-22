"""P1, Chapter 2, fig:mol-silicon-budget. The parts of the error of the battery and of the ball, side by side."""

import csv
import math
from pathlib import Path

from _p1_02 import EURO1, MARK, tint

from chb.figlib import FULL, figure

BALL = {r["part"]: (float(r["relative_uncertainty_1e-9"]), float(r["share_percent"])) for r in csv.DictReader(
    Path("data/P1/silicon-cell/extract/budget-s5c.csv").read_text().splitlines())}
TOTAL = BALL.pop("Total")[0]
squares = {k: v[0] ** 2 for k, v in BALL.items()}
assert abs(math.sqrt(sum(squares.values())) - TOTAL) < 0.5
SHARE = {k: 100 * v / sum(squares.values()) for k, v in squares.items()}
assert all(abs(SHARE[k] - BALL[k][1]) < 0.7 for k in BALL)
READ = {"volume": 2.1, "current": 2.0, "temperature": 1.1, "pressure": 1.0, "time": 0.3}      # percent, eq:mol-budget
whole = sum(v * v for v in READ.values())
assert f"{math.sqrt(whole):.1f}" == "3.3"
TUBE = [(k, 100 * v * v / whole) for k, v in READ.items()]
KILO = [("volume", SHARE["Sphere volume"]), ("skin", SHARE["Surface characterization"]),
        ("cell", SHARE["Lattice parameter"]), ("atom", SHARE["Molar mass"]),
        ("rest", SHARE["Sphere mass"] + SHARE["Point defects"])]
assert abs(sum(v for _, v in KILO) - 100) < 1e-9 and [round(v) for _, v in KILO] == [59, 23, 6, 6, 6]


@figure("p1-02-silicon-budget", size=(FULL, 1.9), kind="graph",
        alt="Two bars of equal length, cut into the parts of the squared error. The battery, 3.3 percent: volume 41, "
            "current 37, temperature 11, pressure 9, time 1. The ball of silicon, 0.0000021 percent: volume 59, skin of "
            "oxide 23, cell 6, one atom 6, the rest 6.")
def silicon_budget(c):
    k = 0.137
    for y, name, words, parts, colour in ((1.9, "battery", "3.3 percent", TUBE, EURO1),
                                          (0, "ball", "0.000 002 1 percent", KILO, MARK)):
        c.text((0, y + 0.95), f"The {name}: {words}", pos="right", gap=0)
        x = 0
        for i, (what, v) in enumerate(parts):
            w = k * v
            c.polygon([(x, y), (x + w, y), (x + w, y + 0.62), (x, y + 0.62)], color=colour, width=0.7,
                      fill=tint(colour, 0.45 + 0.12 * i))
            if v > 2:
                c.text((x + w / 2, y + 0.31), {"temperature": "temp.", "pressure": "press."}.get(what, what))
            x += w

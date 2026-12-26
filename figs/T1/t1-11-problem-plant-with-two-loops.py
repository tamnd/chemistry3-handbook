"""T1, Chapter 11, problem. Four boxes P, Q, R, S in a row, with two ways back: from R to P and from S to Q."""

from _t1 import arrow, page, words
from _t1_05 import block
from _t1_11 import NH3, ROUND

from chb.figlib import FULL, figure

H = 2.35
WAYS = {("P", "Q"), ("Q", "R"), ("R", "S"), ("R", "P"), ("S", "Q")}
assert {("P", "Q"), ("Q", "R"), ("R", "P")} & {("Q", "R"), ("R", "S"), ("S", "Q")} == {("Q", "R")} and len(WAYS) == 5


@figure("t1-11-problem-plant-with-two-loops", size=(FULL, H), kind="drawing",
        alt="Four boxes in a row, P, Q, R and S, joined by arrows from left to right. An arrow runs back over the top from R to P, and another one runs back below from S to Q. Arrows from outside come into P and into Q. The product leaves S to the right.")
def way(c):
    page(c, FULL, H)
    y, w, h = 3.0, 1.2, 1.1
    x = dict(P=2.95, Q=5.65, R=8.35, S=11.05)
    for n, v in x.items():
        block(c, v, y, n, w, h)
    for p, q in ("PQ", "QR", "RS"):
        arrow(c, [(x[p] + w / 2, y), (x[q] - w / 2, y)], width=1.4)
    arrow(c, [(0.4, y), (x["P"] - w / 2, y)], width=1.4)
    arrow(c, [(x["S"] + w / 2, y), (13.1, y)], colour=NH3, width=1.4)
    arrow(c, [(x["R"], y + h / 2), (x["R"], 5.1), (x["P"], 5.1), (x["P"], y + h / 2)], "round", width=1.4)
    arrow(c, [(x["S"], y - h / 2), (x["S"], 0.9), (x["Q"] + 0.25, 0.9), (x["Q"] + 0.25, y - h / 2)], "round", width=1.4)
    arrow(c, [(x["Q"] - 0.25, 0.7), (x["Q"] - 0.25, y - h / 2)], width=1.4)
    words(c, 1.25, y + 0.4, "from outside", colour="mutedtext")
    words(c, x["Q"] - 0.45, 0.95, "from outside", pos="left", gap=0, colour="mutedtext")
    words(c, 12.4, y + 0.4, "product", colour=NH3)
    words(c, (x["P"] + x["R"]) / 2, 5.45, "from R to P", colour=ROUND)
    words(c, (x["Q"] + x["S"]) / 2, 1.25, "from S to Q", colour=ROUND)

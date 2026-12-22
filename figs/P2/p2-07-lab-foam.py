"""P2, Chapter 7, fig:cat-lab-foam. The yeast lab, simulated: the height of the foam in the four cups, and what each cup loses.

No reader has done the lab yet. We chose the half-lives of the peroxide (120, 60 and 30 s), the life of the foam (120 s), 0.05 g of
water that dries off, and the scatter. The oxygen is computed from the label of the bottle. The seed is fixed."""

import math
import random

from _p2_07 import MARK, O2, PEROXIDE, RED, YEAST

from chb.figlib import FULL, figure
from chb.figlib import physics as pl

MOL = 20.0 * 0.030 / 34.01                             # mol of H2O2 in 20 g of a 3.0 percent solution
GAS = 1000 * 0.082057 * 293.15 * MOL / 2               # mL of O2 at 20 °C and 1 atm
LOSS = 16.00 * MOL                                     # g of O2
AREA = math.pi * 3.5 ** 2                              # cm^2, a cup 7 cm wide
assert (round(1000 * MOL, 1), round(GAS, -1), round(LOSS, 2)) == (17.6, 210, 0.28)
FOAM_LIFE, DRIED, END = 120.0, 0.05, 900.0             # s, g, s
CUPS = {"A": (0.25, 120.0, RED), "B": (0.50, 60.0, MARK), "C": (1.00, 30.0, YEAST)}    # yeast in g, half-life in s, colour
TIMES = (10, 20, 30, 40, 60, 90, 120, 180, 240, 300)


def foam(t, half):
    """cm of foam at t: gas comes at a rate of order one, and the bubbles break with their own rate."""
    k, b = math.log(2) / half, 1 / FOAM_LIFE
    return GAS / AREA * k / (k - b) * (math.exp(-b * t) - math.exp(-k * t))


def rise(half, high=1.0):
    return next(t / 10 for t in range(1, 3000) if foam(t / 10, half) >= high)


RND = random.Random(77)
READ = {n: [max(0.0, round(foam(t, h) + RND.gauss(0, 0.1), 1)) for t in TIMES] for n, (_, h, _) in CUPS.items()}
WEIGH = {n: round(LOSS * (1 - 0.5 ** (END / h)) + DRIED + RND.gauss(0, 0.01), 2) for n, (_, h, _) in CUPS.items()}
WEIGH["D"] = round(DRIED + RND.gauss(0, 0.01), 2)
ONE = {n: round(rise(h)) for n, (_, h, _) in CUPS.items()}
# The table of the lab prints these numbers.
READ_TEXT = {"A": [0.3, 0.5, 0.8, 1.1, 1.3, 1.6, 1.5, 1.6, 1.5, 1.3],
             "B": [0.4, 1.0, 1.7, 1.8, 2.2, 2.5, 2.1, 1.9, 1.5, 1.1],
             "C": [1.2, 2.0, 2.3, 2.7, 3.1, 3.0, 2.7, 1.9, 1.0, 0.8]}
WEIGH_TEXT = {"A": 0.35, "B": 0.34, "C": 0.35, "D": 0.05}
ONE_TEXT = {"A": 42, "B": 19, "C": 9}
assert READ == READ_TEXT and WEIGH == WEIGH_TEXT and ONE == ONE_TEXT, (READ, WEIGH, ONE)


@figure("p2-07-lab-foam", size=(FULL, 2.9), kind="graph",
        alt="Two graphs, both simulated. (a) The height of the foam against the time. With 1 gram of yeast it rises to about 3 "
            "centimetres in one minute and falls. With 0.5 gram it rises to about 2.4 centimetres and with 0.25 gram to about 1.7, "
            "later each time. With starch in place of yeast there is no foam. (b) The mass that each cup loses against the "
            "yeast: about 0.33 gram for all three amounts, and 0.05 gram for the cup with starch and no yeast.")
def lab_foam(c):
    f = pl.Frame(c, (0, 310), (0, 3.6), box=(0, 0, 3.3, 2.4))
    f.axes("t", r"\mathrm{foam}", "s", "cm", xticks=(0, 60, 120, 180, 240, 300), yticks=(0, 1, 2, 3), over=0.15)
    for i, (n, (grams, half, colour)) in enumerate(CUPS.items()):
        f.curve(lambda t, h=half: foam(t, h), color=colour, dash=("dotted", "dashed", "solid")[i])
        for t, y in zip(TIMES, READ[n], strict=True):
            c.point(f(t, y), color=colour, hollow=i == 1, r=2.0)
    for y, n, dash in ((3.35, "C", "solid"), (3.0, "B", "dashed"), (2.65, "A", "dotted")):
        c.segment(f(182, y), f(206, y), color=CUPS[n][2], dash=dash, width=1.2)
        c.text(f(210, y), f"{n}, {CUPS[n][0]:.2f} g", pos="right", color=CUPS[n][2], gap=2)
    c.segment(f(0, 0), f(310, 0), color=PEROXIDE, width=2.2)
    c.text(f(215, 0), "D, starch", pos="above", color=PEROXIDE, gap=3)
    c.text((1.65, -0.62), "(a) foam, simulated")
    g = pl.Frame(c, (0, 1.15), (0, 0.42), box=(4.3, 0, 6.2, 2.4))
    g.axes(r"\mathrm{yeast}", r"\mathrm{loss}", "g", "g", xticks=(0, 0.25, 0.5, 1), yticks=(0, 0.1, 0.2, 0.3, 0.4),
           xticklabels=("0", "0.25", "0.5", "1"), over=0.15)
    g.curve(lambda x: DRIED + LOSS * x / 0.25, 0, 0.32, color=RED, dash="dashed")
    c.text(g(0.2, 0.2), "if it went with the yeast", pos="right", gap=0, color=RED)
    c.segment(g(0, LOSS + DRIED), g(1.15, LOSS + DRIED), color=O2, width=1.0)
    for n, (grams, _, colour) in CUPS.items():
        g.errorbars([grams], [WEIGH[n]], yerr=[0.02], color=colour)
        c.text(g(grams, WEIGH[n]), n, pos="left" if n == "A" else "above", gap=5 if n == "A" else 9, color=colour)
    g.errorbars([0], [WEIGH["D"]], yerr=[0.02], color=PEROXIDE)
    c.text(g(0.12, WEIGH["D"]), "D, starch", pos="right", gap=6, color=PEROXIDE)
    c.text((5.3, -0.62), "(b) loss, simulated")

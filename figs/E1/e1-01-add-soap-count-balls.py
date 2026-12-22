"""E1, Chapter 1, fig:soa-add-soap-count-balls. Single molecules and molecules in balls, while surfactant is added to water.

The model of two straight lines: up to 8.2 thousandths of a mole in a litre each molecule stays single, and above it each further
one goes into a ball. In the frames one molecule stands for a thousandth of a mole in a litre."""

from _e1 import MINUS, TAIL, page, surfactant, water
from _e1_01 import STRUT
from _e1_tails import ball

from chb.figlib import FULL, figure
from chb.figlib import physics as pl

CMC, LAST, BALL = 8.2, 24.0, 12
FRAMES = (4, 8, 20)
SPOTS = [(0.45, 0.45, 30), (2.3, 2.35, 200), (0.5, 2.3, -35), (3.35, 0.95, 120), (1.35, 1.4, 20), (3.0, 2.6, -40), (1.7, 0.4, 15), (3.6, 1.75, 170)]
ROUND = [(0.35, 0.35, 0), (0.35, 2.75, 0), (3.6, 0.3, 180), (3.65, 2.75, 180), (0.3, 1.05, 90), (3.7, 1.15, 90), (1.45, 0.28, 0), (1.5, 2.85, 0)]


def single(x):
    return min(x, CMC)


def in_balls(x):
    return max(0.0, x - CMC)


@figure("e1-01-add-soap-count-balls", size=(FULL, 3.55), kind="graph",
        alt="Above, three frames of water with 4, 8 and 20 thousandths of a mole of surfactant in a litre: four single molecules, eight single molecules, "
            "and eight single molecules beside one ball of twelve. Below, a graph. The line of the single molecules rises to 8.2 and then stays level. The "
            "line of the molecules in balls is at zero up to 8.2 and then rises.")
def add_soap(c):
    page(c, FULL, 3.55)
    f = pl.Frame(c, (0, LAST), (0, 17), box=(1.2, 1.15, 12.4, 4.15))
    f.axes("", "", xticks=[0, 4, 8, 12, 16, 20, 24], yticks=[0, 4, 8, 12, 16])
    c.path([f(0, 0), f(CMC, CMC), f(LAST, CMC)], color=MINUS, width=1.6)
    c.path([f(0, 0), f(CMC, 0), f(LAST, in_balls(LAST))], color="#B45309", width=1.6, dash="dashed")
    c.text(f(13.2, 9.7), STRUT + "single molecules", color=MINUS)
    c.text(f(14.7, 3.3), STRUT + "in balls", color="#B45309")
    c.text((6.8, 0.3), STRUT + "surfactant added, in thousandths of a mole in a litre")
    c.text((0.45, 2.65), STRUT + "in the water", color=TAIL, turn=90)
    for x0, amount in zip((0.3, 4.75, 9.2), FRAMES, strict=True):
        water(c, x0, 5.5, x0 + 4.0, 8.65, skin=False)
        n = round(single(amount))
        balls = round(in_balls(amount) / BALL)
        assert n + BALL * balls == amount
        for dx, dy, a in (ROUND if balls else SPOTS)[:n]:
            surfactant(c, (x0 + dx, 5.5 + dy), a, length=0.55, r=0.13, bend=20)
        if balls:
            assert ball(c, (x0 + 2.0, 7.08), BALL, length=0.62, r=0.13, core=0.1) < 1.1
        c.arrow((x0 + 2.0, 5.42), f(amount, single(amount) + 0.5), color="muted", width=0.7)
        c.text((x0 + 2.0, 8.83), STRUT + str(amount))

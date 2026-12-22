"""P2, Chapter 1, fig:eqp-lab-loss-against-soda. The promise of the equation and the simulated loss of six cups."""

from _p2_01 import CO2, MARK
from _p2_01_lab import LOSS, SODA, bend, level

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

ALT = ("A graph of the loss of mass against the mass of baking soda with 5.0 g of citric acid. The line of the equation rises to 3.44 g at 6.56 g of "
       "soda and is level after that. Six simulated points lie a little below it. Two dashed lines show the levels for "
       "two and for four units of soda for each unit of acid, at 2.29 g and 4.58 g, and the points are far from both.")


@figure("p2-01-lab-loss-against-soda", size=(FULL, 3.0), aspect="auto", alt=ALT, kind="graph")
def lab_loss(c):
    f = ph.Frame(c, (0, 11), (0, 5))
    f.axes(r"\text{soda}", r"\text{loss}", "g", "g", xticks=range(0, 11, 2), yticks=range(6), over=(0.3, 0.3))
    for k in (2, 4):
        f.curve(([bend(k), 10.7], [level(k), level(k)]) if k == 2 else ([bend(3), bend(4), 10.7], [level(3), level(4), level(4)]),
                color="muted", dash="dashed", width=0.9)
    f.curve(([0, bend(), 10.7], [0, level(), level()]), color=MARK)
    c.points(f.pts(SODA, LOSS), color=CO2, r=2.6)
    c.text(f(10.6, level(4)), "if one acid took 4 soda", pos="above left", color="muted", gap=3, halo=True)
    c.text(f(10.6, level(2)), "if one acid took 2 soda", pos="below left", color="muted", gap=3, halo=True)
    c.text(f(0.3, 3.5), "the equation: 3 soda for one acid", pos="right", color=MARK, gap=0, halo=True)
    c.text(f(4.2, 1.25), "six cups, simulated", pos="right", color=CO2, gap=0, halo=True)

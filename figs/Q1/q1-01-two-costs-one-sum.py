"""Q1, Chapter 1, fig:col-two-costs. The price, the pull and their sum for hydrogen."""

from _q1 import GREY, KINETIC, POTENTIAL, TOTAL, page
from _q1_01 import A0, RY, graph, total, two_costs

from chb.figlib import FULL, figure

assert min(range(20, 200), key=total) == 53 and abs(total(A0) + RY) < 1e-9


@figure("q1-01-two-costs-one-sum", size=(FULL, 3.4), kind="graph", aspect="auto",
        alt="Three curves against the distance r from 0 to 250 picometres. The price falls from high values. The pull rises from deep "
            "negative values. Their sum comes down steeply, crosses zero at 26 picometres, has its lowest place at 52.9 picometres "
            "with minus 13.6 electronvolts, and rises slowly towards zero.")
def one_sum(c):
    page(c, FULL, 3.4)
    f = graph(c, (0, 250), (-45, 45), (1.3, 1.25, 12.9, 7.6), (0, 50, 100, 150, 200, 250), (-40, -20, 0, 20, 40), "$r$ in pm", "energy in eV", zero=True)
    two_costs(c, f, 45, 250)
    q = f(A0, -RY)
    c.segment((q[0], f(0, -45)[1]), q, color=GREY, width=0.7, dash="dotted")
    c.points([q], color=TOTAL, r=3.0)
    c.text(f(60, -7.5), "52.9 pm, −13.6 eV", pos="right", gap=0)
    c.text(f(58, 18), "price of the room", pos="right", gap=0, color=KINETIC)
    c.text(f(56, -32), "gain from the pull", pos="right", gap=0, color=POTENTIAL)
    c.text(f(20.5, 30), "sum", pos="left", gap=3, color=TOTAL)

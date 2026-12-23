"""Q1, Chapter 1, fig:col-summary. The two costs, their sum, and size, energy and scaling."""

from _q1 import GREY, KINETIC, POTENTIAL, STRUT, TOTAL, page, tint
from _q1_01 import A0, RY, graph, two_costs

from chb.figlib import FULL, figure


@figure("q1-01-summary-two-costs", size=(FULL, 2.8), kind="graph", aspect="auto",
        alt="Left, the curves of the price, the pull and the sum with the lowest place. Right, three lines: the size is a zero, 53 "
            "picometres; the energy is minus 13.6 electronvolts; with a charge Z the size is divided by Z and the energy is "
            "multiplied by the square of Z.")
def summary(c):
    page(c, FULL, 2.8)
    f = graph(c, (0, 200), (-40, 40), (1.2, 1.2, 7.4, 6.1), (0, 50, 100, 150, 200), (-40, -20, 0, 20, 40), "$r$ in pm", "energy in eV", zero=True)
    two_costs(c, f, 40, 200)
    c.points([f(A0, -RY)], color=TOTAL, r=2.8)
    c.text(f(52, 19), "price $1/r^2$", pos="right", gap=0, color=KINETIC)
    c.text(f(58, -31), "pull $-1/r$", pos="right", gap=0, color=POTENTIAL)
    c.text(f(75, -6.5), "sum", pos="right", gap=0)
    for y, a, b in ((5.3, "size", "$a_0$ = 53 pm"), (3.7, "energy", "−13.6 eV"), (2.1, "charge $Z$", "$a_0/Z$ and $Z^2$")):
        c.polygon([(8.2, y - 0.62), (13.2, y - 0.62), (13.2, y + 0.62), (8.2, y + 0.62)], fill=tint(GREY, 0.88), color=None)
        c.text((8.4, y), STRUT + a, pos="right", gap=0, color=GREY)
        c.text((13.0, y), STRUT + b, pos="left", gap=0)

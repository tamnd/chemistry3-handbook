"""B1, Chapter 9, fig:inh-problem-unknown. Three brakes P, Q and R as curves, and a brake as five and five rates."""

from _b1 import page
from _b1_03 import graph
from _b1_08 import dot, law, line, plain, say
from _b1_09 import BRAKE, FREE
from chb.figlib import FULL, figure

CURVES = ((10, 2, FREE, "dashed", ""), (10, 6, "#7C3AED", "solid", "P"), (5, 2, "#0F6868", "solid", "Q"), (5, 1, BRAKE, "solid", "R"))
RATES = ((1, 4.1, 1.6), (2, 6.6, 2.7), (5, 11.0, 4.5), (10, 14.4, 5.6), (20, 16.6, 6.7))


@figure("b1-09-problem-unknown-brake", size=(FULL, 3.0), kind="graph",
        alt="Left, four curves of the rate against the substrate up to 40 mmol/L. The grey dashed one goes to 10 with its half at 2; P goes to 10 with its half at 6; Q goes to 5 with its half at 2; R goes to 5 with its half at 1. "
            "Right, five open rings from 4.1 to 16.6 and five full dots from 1.6 to 6.7 against the substrate from 1 to 20 mmol/L.")
def draw(c):
    page(c, FULL, 3.0)
    at = graph(c, 1.05, 1.35, 4.9, 5.2, (0, 40), (0, 10.5), (0, 10, 20, 30, 40), (0, 2.5, 5, 7.5, 10), "substrate in mmol/L", "rate in µmol/(L min)", fx=plain, fy=plain)
    for top, km, ink, dash, name in CURVES:
        line(c, at, lambda s, k=km, r=top: law(s, k, r), 0, 40, ink, 2.0, dash, power=2)
        if name:
            y = at(0, law(40, km, top))[1] + {"P": 0, "Q": -0.14, "R": 0.14}[name]
            c.text((at(40, 0)[0] + 0.1, y), rf"\textit{{{name}}}", pos="right", color=ink, gap=2)
    at = graph(c, 7.75, 1.35, 5.2, 5.2, (0, 21), (0, 18), (0, 5, 10, 15, 20), (0, 5, 10, 15), "substrate in mmol/L", "rate in µmol/(L min)", fx=plain, fy=plain)
    for s, free, slow in RATES:
        c.circle(at(s, free), 0.11, n=30, fill="white", color="ink", width=1.4)
        dot(c, at(s, slow), BRAKE, 0.12)
    say(c, at(10, 14.4), "without", 300, "ink", gap=7)
    say(c, at(10, 5.6), "with", 300, BRAKE, gap=7)

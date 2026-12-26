"""P7, Chapter 6, fig:ent-no-heat-voltage. The heat of a hydrogen cell in both directions."""

from _p7 import STRUT, page
from _p7_06 import CELLS, graph, say

from chb.figlib import FULL, MARK, figure

H = CELLS["hydrogen"]
assert (round(H.e, 3), round(H.tn, 3), round(H.tn - 1.30, 2), round(H.tn - 0.7, 2)) == (1.229, 1.481, 0.18, 0.78)


@figure("p7-06-no-heat-voltage", size=(FULL, 3.0), kind="graph",
        alt="Heat in watts for one ampere against the voltage from 0.6 to 2 volts. Left of 1.229 volts the cell gives current, and its heat falls from 0.88 to 0.25 watts. At 1.229 volts the line "
            "jumps to minus 0.25, because the current turns round. It rises through zero at 1.481 volts and reaches 0.52 at 2 volts.")
def valley(c):
    page(c, FULL, 3.0)
    f = graph(c, (0.6, 2.0), (-0.5, 1.0), (1.6, 1.25, 12.6, 6.7), (0.6, 0.8, 1.0, 1.2, 1.4, 1.6, 1.8, 2.0), (-0.5, 0, 0.5, 1), "voltage at the ends, V", "heat given for one ampere, W",
              yl=["−0.5", "0", "0.5", "1.0"])
    c.segment(f(0.6, 0), f(2.0, 0), width=1.0)
    f.curve(([0.6, H.e], [H.tn - 0.6, H.tn - H.e]), width=1.9, color="ink")
    f.curve(([H.e, 2.0], [H.e - H.tn, 2.0 - H.tn]), width=1.9, color="accent")
    c.segment(f(H.e, H.tn - H.e), f(H.e, H.e - H.tn), width=0.7, dash="dotted")
    c.circle(f(H.tn, 0), 0.1, color="accent", fill="accent", layer=MARK)
    say(c, f(H.tn + 0.01, -0.09), "1.481 V: no heat", gap=2, color="accent")
    say(c, f(H.e, 0.42), "1.229 V: at rest", pos="right", gap=2)
    c.text(f(0.66, 0.42), STRUT + "gives current", pos="right", gap=0)
    c.text(f(0.66, 0.27), STRUT + "and heat", pos="right", gap=0)
    c.text(f(1.66, 0.55), STRUT + "splits water", pos="right", gap=0, color="accent")
    c.text(f(0.66, -0.33), STRUT + "below zero: the cell takes heat", pos="right", gap=0, color="mutedtext")

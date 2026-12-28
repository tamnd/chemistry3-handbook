"""T3, Chapter 4, fig:svt-sphere. The cut through the room at the height of the solid, with the ball round it."""

import math

from _t3 import MASS, ROUND, page
from _t3_04 import FAR, LIQUIDS, REACH, SOLID, beside, dot, ring, sheet

from chb.figlib import figure


@figure("t3-04-sphere-of-a-solid", size=(5.3, 3.5), kind="graph", aspect="auto",
     alt="A sheet with hydrogen bonds to the right and charged ends up. A violet circle of radius 5 lies round the invented solid at 12 and 8. 1-butanol and 2-propanol lie inside, at the right and low. Acetone, ethyl acetate and butyl acetate lie outside at the left, ethanol outside at the right.")
def sphere(c):
    page(c, 5.3, 3.5)
    p = sheet(c, 1.2, 1.6, (0, 25), (0, 15), 0.435)
    u, v = SOLID[2], SOLID[1]
    ring(c, p, REACH)(u, v)
    a = math.radians(125)
    end = p.at(u + REACH * math.cos(a), v + REACH * math.sin(a))
    c.arrow(p.at(u, v), end, color=ROUND, width=0.9)
    q = p.at(u - 2.2, v + 2.0)
    beside(c, q, "5", "left", 0.1, color=ROUND)
    dot(c, p.at(u, v), "square", ROUND, 0.12)
    beside(c, p.at(u, v), "solid", "right", 0.22, color=ROUND)
    for name, pos in (("ethanol", "right"), ("2-propanol", "right"), ("1-butanol", "left"), ("acetone", "left"), ("ethyl acetate", "left"), ("butyl acetate", "left")):
        at = LIQUIDS[name].place
        inside = FAR[name] < REACH
        dot(c, p.at(at[2], at[1]), "dot" if inside else "ring", MASS, 0.1)
        beside(c, p.at(at[2], at[1]), name + (f", {FAR[name]:.1f}" if inside else ""), pos)

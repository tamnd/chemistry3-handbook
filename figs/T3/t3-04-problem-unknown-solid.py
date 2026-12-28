"""T3, Chapter 4, fig:svt-unknown. Seven tests on one solid, on the sheet of the map."""

from _t3 import MASS, page
from _t3_04 import LIQUIDS, beside, dot, sheet

from chb.figlib import figure


@figure("t3-04-problem-unknown-solid", size=(5.3, 3.4), kind="graph", aspect="auto",
     alt="The sheet with hydrogen bonds to the right and charged ends up. Full points: acetone at 7.0 and 10.4, dichloromethane at 7.1 and 7.3, ethyl acetate at 7.2 and 5.3, butyl acetate at 6.3 and 3.7. Open rings: 1-butanol at 15.8 and 5.7, limonene at 4.3 and 1.8, toluene at 2.0 and 1.4.")
def unknown(c):
    page(c, 5.3, 3.4)
    p = sheet(c, 1.2, 1.6, (0, 20), (0, 12), 0.5)
    for name, yes, pos in (("acetone", 1, "right"), ("ethyl acetate", 1, "right"), ("butyl acetate", 1, "right"), ("dichloromethane", 1, "right"), ("1-butanol", 0, "right"), ("limonene", 0, "right"), ("toluene", 0, "above")):
        at = LIQUIDS[name].place
        q = p.at(at[2], at[1])
        dot(c, q, "dot" if yes else "ring", MASS, 0.11)
        beside(c, q, name, pos)
    dot(c, (6.9, 8.1), "dot", MASS, 0.11)
    beside(c, (6.9, 8.1), "dissolves it", "right")
    dot(c, (9.9, 8.1), "ring", MASS, 0.11)
    beside(c, (9.9, 8.1), "does not", "right")

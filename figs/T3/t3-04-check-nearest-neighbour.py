"""T3, Chapter 4, fig:svt-check-neighbour. A new solid and six liquids on the sheet."""

from _t3 import MASS, ROUND, page
from _t3_04 import LIQUIDS, beside, distance, dot, sheet

from chb.figlib import figure


@figure("t3-04-check-nearest-neighbour", size=(5.3, 3.4), kind="graph", aspect="auto",
     alt="The sheet with hydrogen bonds to the right and charged ends up. A violet square marked X stands at 9 and 4. Six liquids: ethyl acetate at 7.2 and 5.3, butyl acetate at 6.3 and 3.7, dichloromethane at 7.1 and 7.3, acetone at 7.0 and 10.4, 1-butanol at 15.8 and 5.7, 2-propanol at 16.4 and 6.1.")
def neighbour(c):
    page(c, 5.3, 3.4)
    p = sheet(c, 1.2, 1.6, (0, 20), (0, 12), 0.5)
    x = (16.0, 4.0, 9.0)
    dot(c, p.at(x[2], x[1]), "square", ROUND, 0.13)
    beside(c, p.at(x[2], x[1]), "X", "right", 0.24, color=ROUND)
    for name, pos in (("2-propanol", "right"), ("1-butanol", "below"), ("acetone", "left"), ("ethyl acetate", "left"), ("butyl acetate", "left"), ("dichloromethane", "left")):
        at = LIQUIDS[name].place
        dot(c, p.at(at[2], at[1]), "dot", MASS, 0.1)
        beside(c, p.at(at[2], at[1]), name, pos)
    assert [round(distance(LIQUIDS[n].place, x), 1) for n in ("ethyl acetate", "butyl acetate", "dichloromethane")] == [2.3, 2.7, 4.3]

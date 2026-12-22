"""P2, Chapter 6, fig:fas-order-is-not-coefficient. In two of five reactions the orders are not the coefficients."""

from _p2_06 import MARK

from chb.figlib import BACK, WIDE, figure, tint
from chb.figlib import chem as ch

# The reaction and the measured order of each reactant: daniels1921, perrine1953, and for the last three atkinson2004
# (pages 1573, 1574 and 1580).
ROWS = (({"N2O5": 2}, {"NO2": 4, "O2": 1}, (1,)),
        ({"NO2": 2, "F2": 1}, {"NO2F": 2}, (1, 1)),
        ({"NO": 1, "O3": 1}, {"NO2": 1, "O2": 1}, (1, 1)),
        ({"NO": 1, "NO3": 1}, {"NO2": 2}, (1, 1)),
        ({"NO": 2, "O2": 1}, {"NO2": 2}, (2, 1)))
SAME = [tuple(left.values()) == orders for left, _, orders in ROWS]
assert SAME == [False] * 2 + [True] * 3
WRONG = "#8E2430"


@figure("p2-06-order-is-not-coefficient", size=(WIDE, 2.4), kind="drawing",
        alt="A table of five reactions with the coefficients of the reactants and their measured orders. For N2O5 and "
            "for NO2 with F2 the two sets of numbers differ. For NO with ozone, NO with NO3 and NO with O2 they are "
            "the same.")
def order_is_not_coefficient(c):
    c.text((7.9, 0.95), "coefficients", pos="center")
    c.text((11.3, 0.95), "orders", pos="center")
    for i, (left, right, orders) in enumerate(ROWS):
        y = -i - (0.35 if SAME[i] else 0)
        c.label((0, y), ch.equation(left, right), pos="right", gap=0)
        colour = MARK if SAME[i] else WRONG
        c.path([(6.6, y - 0.4), (12.5, y - 0.4), (12.5, y + 0.4), (6.6, y + 0.4)], color=None, fill=tint(colour, 0.86),
               closed=True, layer=BACK)
        for x, numbers in ((7.9, left.values()), (11.3, orders)):
            c.label((x, y), r",\ ".join(map(str, numbers)), pos="center", color="ink")
        c.label((9.75, y), "=" if SAME[i] else r"\neq", pos="center", color=colour)

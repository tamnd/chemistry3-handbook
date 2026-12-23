"""E1, Chapter 7, fig:bak-gas-chooser. The gas from 5 g of baking soda against the mass of cream of tartar, and what is left over."""

from _e1_07 import SPOON, TARTAR, M, gas, page, ph

from chb.figlib import FULL, figure

H = 2.85


def litres(acid):
    return gas(SPOON, acid / M["KC4H5O6"])


assert round(litres(5.6), 2) == 0.73 and round(litres(TARTAR), 2) == round(litres(20), 2) == 1.46


@figure("e1-07-gas-chooser", size=(FULL, H), kind="graph",
        alt="A graph of the gas in litres against the grams of cream of tartar for 5 g of baking soda. The line rises from zero to 1.46 L at 11.2 g and is flat after that. "
            "Left of the bend baking soda is left over, right of it acid.")
def gas_chooser(c):
    page(c, FULL, H)
    f = ph.Frame(c, (0, 20), (0, 1.8), box=(1.3, 1.0, 11.2, 6.3))
    f.axes("", "", xticks=(0, 5, 10, 15, 20), yticks=(0, 0.5, 1.0, 1.5), yticklabels=("0", "0.5", "1.0", "1.5"), over=(0.2, 0.25))
    c.text((1.3, 6.9), "gas (L)", pos="right", gap=2)
    c.text((11.45, 0.45), "cream of tartar (g)", pos="left", gap=0)
    c.path([f(0, 0), f(TARTAR, litres(TARTAR)), f(20, litres(20))], color="accent", width=2.0)
    c.segment(f(TARTAR, 0), f(TARTAR, litres(TARTAR)), color="muted", dash="dashed", width=0.9)
    c.point(f(TARTAR, litres(TARTAR)), r=2.4)
    c.text(f(TARTAR, 1.62), "11.2 g and 1.46 L", pos="left", gap=0)
    c.text(f(10.6, 0.27), "baking soda left over", pos="left", gap=0, color="mutedtext")
    c.text(f(15.7, 0.27), "acid left over", color="mutedtext")
    c.text(f(15.7, 1.28), "no more gas", color="mutedtext")

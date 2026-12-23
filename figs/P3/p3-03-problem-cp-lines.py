"""P3, Chapter 3, fig:tab-problem-cp. The heat capacities of an invented reaction."""

from _p3_03 import HEAT, NIT, page, physics, words

from chb.figlib import FULL, figure

W = 0.85 * FULL


@figure("p3-03-problem-cp-lines", size=(W, 2.7), aspect="auto", kind="graph",
        alt="Heat capacity against temperature from 300 to 900 K. The dashed line of the reactants is flat. The full line of the products climbs in a straight line, starts below "
            "the other, crosses it at 600 K and ends above it.")
def lines(c):
    page(c, W, 2.7)
    f = physics.Frame(c, (250, 950), (30, 125), box=(0.9, 1.1, 11.1, 6.0))
    f.axes("", "", "", "", xticks=(300, 400, 500, 600, 700, 800, 900), yticks=())
    assert 50 + 60 * (600 - 300) / 600 == 80
    c.segment(tuple(f(300, 80)), tuple(f(900, 80)), color=NIT, width=1.8, dash="dashed")
    c.segment(tuple(f(300, 50)), tuple(f(900, 110)), color=HEAT, width=2.2)
    words(c, *f(385, 88), "reactants", NIT)
    words(c, *f(770, 106), "products", HEAT)
    c.text((0.4, 6.4), r"$C_p$", color="mutedtext", pos="right", gap=0)
    words(c, 6.0, 0.35, "temperature in K")

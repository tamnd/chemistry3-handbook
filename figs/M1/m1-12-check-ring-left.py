"""M1, Chapter 12, fig:rop-check-left. The line of a ring that is made up, with a heat of 20 kJ/mol and an entropy of 50 J/(mol K)."""

from _m1_12 import FULL, ONE, dot, figure, graph, page, stays, words

WIDE = 0.8 * FULL


@figure("m1-12-check-ring-left", size=(WIDE, 2.5), kind="graph",
        alt="The ring that is left, from 0 to 2.5 moles for each litre, against the temperature from 0 to 200 degrees Celsius. A line bends upward. It meets 2 moles for each litre near 180 degrees. The point P on the line is at 80 degrees and about 0.45 moles for each litre.")
def f(c):
    page(c, WIDE, 2.5)
    p = graph(c, (0, 200), (0, 2.5), (1.2, 1.35, 10.4, 5.6), (0, 40, 80, 120, 160, 200), (0, 0.5, 1, 1.5, 2, 2.5), "temperature, °C", "ring that is left, mol/L")
    c.path([p(t, stays(t, 20, 50)) for t in range(0, 191, 2)], color=ONE, width=1.8)
    assert round(stays(80, 20, 50), 2) == 0.45 and 1.98 < stays(179, 20, 50) < 2.02
    q = p(80, stays(80, 20, 50))
    dot(c, q)
    words(c, q[0] - 0.12, q[1] + 0.33, r"\textbf{P}")

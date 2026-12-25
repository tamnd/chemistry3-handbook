"""M1, Chapter 12, fig:rop-lab. Empty paper for the points of the lab."""

from _m1_12 import FULL, W, figure, graph, page


@figure("m1-12-datalab-square", size=(FULL, 3.0), kind="graph",
        alt="Empty squared paper. The lower scale is the heat that the ring gives off, from 10 to 22 kilojoules for each mole. The scale at the side is the ceiling, from 0 to 180 degrees Celsius.")
def f(c):
    page(c, FULL, 3.0)
    graph(c, (10, 22), (0, 180), (1.4, 1.2, W - 0.4, 6.9), list(range(10, 23)), list(range(0, 181, 20)), "heat given off, $-\\Delta H$, kJ/mol", "ceiling at 1 mol/L, °C")

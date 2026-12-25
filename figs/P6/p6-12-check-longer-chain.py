"""P6, Chapter 12, fig:ups-check-chain. The pull of two chains, one with twice the links."""

from _p6_12 import FULL, MANY, WAY, graph, page, space, words

from chb.figlib import figure


@figure("p6-12-check-longer-chain", size=(FULL, 2.7), kind="graph",
        alt="The pull against the distance of the ends from 0 to 90 nanometres. The curve of B climbs steeply near 45 nanometres, the "
        "one of A near 90. At each force A is twice as long as B.")
def f(c):
    page(c, FULL, 2.7)
    g = graph(c, (1.4, 1.35, 12.2, 5.9), (0, 100), (0, 42), range(0, 101, 20), (0, 20, 40), "distance of the ends in nm", "pull in pN")
    unit = 1.380649e-23 * 298.15 / 1e-9 * 1e12  # kT for a link of 1 nm, in pN
    assert f"{unit:.2f}" == "4.12"
    for name, full, color, dash in (("A", 100, WAY, None), ("B", 50, MANY, "dashed")):
        c.path([g(full * space(10 * i / 200), unit * 10 * i / 200) for i in range(201)], color=color, width=2.0, **({"dash": dash} if dash else {}))
        words(c, *g(full * space(8) + 2, 8 * unit), name, pos="right", color=color)

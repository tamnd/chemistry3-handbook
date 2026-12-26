"""P6, Chapter 12, fig:ups-two-gases. The spread of the energy of argon and of iodine."""

from _p6_12 import FULL, GREY, MANY, R, SMALL, WAY, bell, curve, graph, page, pi, sqrt, words

from chb.figlib import figure


@figure("p6-12-two-gases-two-heats", size=(FULL, 2.7), kind="graph",
        alt="Two bells around zero, the distance from the mean energy in kT from -60 to 60. Argon is narrower, with a spread of 12 kT "
        "and a heat of 1.50 k. Iodine is wider, with 19 kT and 3.44 k.")
def f(c):
    page(c, FULL, 2.7)
    heats = {"argon": 1.5, "iodine": 28.57 / R}
    assert f"{heats['iodine']:.2f}" == "3.44" and [round(sqrt(100 * v)) for v in heats.values()] == [12, 19]
    g = graph(c, (1.3, 1.35, 13.0, 5.9), (-64, 64), (0, 0.038), range(-60, 61, 20), [], "energy minus its mean, in $kT$", "chance")
    for name, color, dash in (("argon", WAY, None), ("iodine", MANY, "dashed")):
        s = sqrt(100 * heats[name])
        curve(c, g, lambda x, s=s: bell(x, 0, s) / (s * sqrt(2 * pi)), -64, 64, color, width=2.0, dash=dash)
        h = bell(1) / (s * sqrt(2 * pi))
        (a, y), (b, _) = g(-s, h), g(s, h)
        c.segment((a, y), (b, y), color=color, width=1.1)
    words(c, *g(17, 0.027), "argon: 12 $kT$, $C_V$ = 1.50 $k$", pos="right", color=WAY)
    words(c, *g(27, 0.0105), "iodine: 19 $kT$, 3.44 $k$", pos="right", color=MANY)
    words(c, *g(-62, 0.034), "100 molecules, 25 °C", pos="right", size=SMALL, color=GREY)

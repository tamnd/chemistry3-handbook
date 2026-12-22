"""P2, Chapter 12, fig:cor-mass-against-charge. The mass of three metals against the charge: three straight lines."""

from _p2_12_push import M_AG, M_AL, M_CU, mass

from chb.figlib import WIDE, figure
from chb.figlib import physics as ph


@figure("p2-12-mass-against-charge", size=(WIDE, 2.9), kind="graph",
        alt="The mass of metal in grams against the charge in coulombs from 0 to 1000. Three straight lines from the "
            "origin: silver reaches 1.12 grams, copper 0.33 and aluminium 0.09. At 360 coulombs two points are marked, "
            "0.402 grams of silver and 0.119 grams of copper.")
def lines(c):
    f = ph.Frame(c, (0, 1000), (0, 1.2), box=(0, 0, 7.6, 4.6))
    f.axes("charge", "mass", xunit="C", yunit="g", xticks=[0, 200, 400, 600, 800, 1000], yticks=[0, 0.2, 0.4, 0.6, 0.8, 1.0, 1.2])
    for m, z, name in ((M_AG, 1, r"silver, $\mathrm{Ag^{+}}$"), (M_CU, 2, r"copper, $\mathrm{Cu^{2+}}$"), (M_AL, 3, r"aluminium, $\mathrm{Al^{3+}}$")):
        f.curve(lambda q, m=m, z=z: mass(q, m, z), 0, 1000)
        c.text((7.8, f(0, mass(1000, m, z))[1] + (0.12 if z == 3 else 0)), name, pos="right", gap=0)
    assert [round(mass(1000, m, z), 2) for m, z in ((M_AG, 1), (M_CU, 2), (M_AL, 3))] == [1.12, 0.33, 0.09]
    f.point(360, mass(360, M_AG, 1))
    f.point(360, mass(360, M_CU, 2))
    c.segment(tuple(f(360, 0)), tuple(f(360, mass(360, M_AG, 1))), color="muted", width=0.6, dash="dashed")
    c.text((f(345, 0)[0], f(0, 0.44)[1]), "0.402 g", pos="left", gap=0, size="footnotesize")
    c.text((f(372, 0)[0], f(0, 0.215)[1]), "0.119 g", pos="right", gap=0, size="footnotesize")

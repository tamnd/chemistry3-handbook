"""P1, Chapter 14, fig:sti-opening. Ethanol and dimethyl ether: the same nine atoms, and boiling points 103 degrees apart."""

from _p1_14 import celsius

from chb.figlib import FULL, figure, glass, models, molecules

TWO = (("ethanol", "structures/ethanol.yaml", 2.1, 20, 12), ("dimethyl ether", "structures/dimethyl-ether.yaml", 8.5, 0, 14))
LOW, HIGH, LONG = -80, 100, 4.7                         # the scale of the thermometers in degrees Celsius
for _, path, *_ in TWO:
    assert molecules.structure(path).formula == "C2H6O"


@figure("p1-14-opening", size=(FULL, 2.6), kind="molecule-3d",
        alt="Two models of molecules, each with two carbon, six hydrogen and one oxygen. In ethanol the oxygen is at the "
            "end and holds a hydrogen. In dimethyl ether it is in the middle between the two carbons. A thermometer "
            "beside each shows the boiling point: 78.5 and minus 24.8 degrees Celsius.")
def opening(c):                                         # one unit is 1 cm
    for name, path, x, turn, tilt in TWO:
        models.molecule(c, molecules.structure(path), turn=turn, tilt=tilt, scale=0.75, at=(x, 2.4))
        c.text((x, 0.0), name)
        t, u = celsius(name), x + 3.5
        glass.thermometer(c, (u, 0.3), length=LONG, reading=(t - LOW) / (HIGH - LOW))
        for k in range(-50, HIGH + 1, 50):
            y = 0.3 + LONG * (k - LOW) / (HIGH - LOW)
            c.segment((u + 0.22, y), (u + 0.36, y), width=0.6)
            c.text((u + 0.36, y), str(k).replace("-", "\N{MINUS SIGN}") if k != HIGH else "100 °C", pos="right", size="footnotesize")
        y = 0.3 + LONG * (t - LOW) / (HIGH - LOW)
        c.text((u - 0.25, y), f"{t:.1f}".replace("-", "\N{MINUS SIGN}") + " °C", pos="left")
    c.view(0, 13.0, -0.3, 5.3)

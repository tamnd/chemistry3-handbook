"""P1, Chapter 14, fig:sti-chain-length. Boiling points of the straight chains from one to nine carbon atoms."""

from _p1_14 import CHAIN, COLD, HOT, celsius

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

USE = {1: "natural gas", 3: "camping gas", 4: "\N{MINUS SIGN}0.5, lighter", 8: "petrol"}


@figure("p1-14-chain-length", size=(FULL, 2.8), aspect="auto", kind="graph",
        alt="A graph of the boiling point in degrees Celsius against the number of carbon atoms in a straight chain. It "
            "rises from minus 161 for methane over minus 42 for propane and 36 for pentane to 151 for nonane, and the "
            "steps get smaller. The first four are gases at 20 degrees, the others liquids.")
def chain_length(c):
    f = ph.Frame(c, (0, 9.8), (-200, 180))
    f.axes("", "t", "", "°C", xticks=[], yticks=range(-200, 151, 50), grid=False)
    c.path([f(0, 20), f(9.6, 20)], color="muted", width=0.8, dash="dashed")
    c.text(f(0.15, 20), "20 °C: liquids above, gases below", pos="above right", color="muted", size="footnotesize")
    pts = [(n + 1, celsius(name)) for n, name in enumerate(CHAIN)]
    c.path([f(*p) for p in pts], color="ink", width=0.8)
    for n, t in pts:
        gas = t < 20
        f.point(n, t, color=COLD if gas else HOT, hollow=gas)
        if n != 4:                                      # the line of 20 degrees is in the way
            c.text(f(n, t), f"{t:.0f}".replace("-", "\N{MINUS SIGN}"), pos="above left", gap=2, size="footnotesize")
        if n in USE:
            c.text(f(n, t), USE[n], pos="below right", gap=4, color=COLD if gas else HOT)
        c.label(f(n, -200), rf"\mathrm{{C_{n}}}", pos="below", tick=True)

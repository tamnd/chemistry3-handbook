"""F1, Chapter 4, fig:slo-units-of-slopes. Six graphs of chemistry and what the slope of each one is."""

from chb.figlib import FULL, figure, table

ROWS = (("angle (°)", "time (min)", "°/min", "how fast the sugar reacts"),
        ("concentration (mol/L)", "time (s)", "mol/(L s)", "rate of a reaction"),
        ("mass (g)", "volume (mL)", "g/mL", "density"),
        ("heat (J)", "temperature (K)", "J/K", "heat capacity"),
        ("charge (C)", "time (s)", "C/s = A", "electric current"),
        ("pH", "volume (mL)", "1/mL", "how steep a titration is"))


@figure("f1-04-units-of-slopes", size=(FULL, 2.0), kind="drawing",
        alt="A table with four columns: what goes up on the graph, what goes to the right, the unit of the slope, and what "
            "the slope is. Mass against volume has grams per millilitre, the density. Heat against temperature has joules "
            "per kelvin, the heat capacity. Charge against time is an electric current.")
def units_of_slopes(c):
    t = table.Table(c, ROWS, pad=0.18, head=("up", "to the right", "unit of slope", "what the slope is"), align="left", height=0.6)
    t.tint(col=2)

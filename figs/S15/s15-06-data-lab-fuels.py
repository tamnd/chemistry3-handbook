"""S15, Chapter 6, fig:lou-data-lab-fuels. Empty axes for the four fuels of the data lab."""

from _s15 import STRUT, page

from chb.figlib import FULL, figure

Y = lambda g: 0.95 + 1.02 * g      # cm on the page for grams of CO2


@figure("s15-06-data-lab-fuels", size=(FULL, 2.1), kind="graph",
        alt="Empty axes with a grid. Up the grams of carbon dioxide from 1.0 g of fuel, from 0 to 3.5 g. Along the foot four places: methane, propane, octane and ethanol.")
def f(c):
    page(c, FULL, 2.1)
    for k in range(8):
        c.segment((2.2, Y(k / 2)), (13.0, Y(k / 2)), color="light", width=0.5)
        if k % 2 == 0:
            c.text((2.1, Y(k / 2)), str(k // 2), pos="left", gap=1)
    c.segment((2.2, Y(0)), (13.0, Y(0)), width=1.0)
    c.arrow((2.2, Y(0)), (2.2, Y(3.85)), width=1.0)
    for k, name in enumerate(("methane", "propane", "octane", "ethanol")):
        c.text((3.7 + 2.6 * k, 0.55), STRUT + name)
        c.segment((3.7 + 2.6 * k, Y(0) - 0.12), (3.7 + 2.6 * k, Y(0)), width=0.8)
    c.text((1.0, 3.2), r"grams of")
    c.text((1.0, 2.75), r"CO$_2$ from")
    c.text((1.0, 2.3), r"1.0 g")

"""P3, Chapter 12, fig:ext-steam-on-carbon. The gas over hot carbon against the temperature."""

from _p3_12 import GAS, at_rest, dot, page, ph, tex

from chb.figlib import FULL, figure

COLOURS = "real"
T = [600 + 10 * k for k in range(81)]


@figure("p3-12-steam-on-carbon", size=(FULL, 3.1), kind="graph",
        alt="Four shares of the gas against the temperature from 600 to 1400 K. Steam falls from 82 percent to nearly nothing at 1200 K. "
            "Hydrogen climbs to 50 percent at 1000 K and stays. Carbon monoxide starts near 0 and climbs from 800 K to 50 percent. Carbon dioxide has a hump of 18 "
            "percent near 800 K. Dots mark 1000 K.")
def steam(c):
    page(c, FULL, 3.1)
    f = ph.Frame(c, (600, 1400), (0, 100), box=(1.3, 1.0, 10.8, 6.8))
    f.axes("T", "\\text{share of the gas}", "K", "\\%", xticks=(600, 800, 1000, 1200, 1400), yticks=(0, 20, 40, 60, 80, 100))
    rows = [at_rest(float(t))[2] for t in T]
    for gas, at in (("H2O", (712, 72)), ("H2", (870, 52)), ("CO", (1040, 33)), ("CO2", (800, 11))):
        f.curve((T, [100 * r[gas] for r in rows]), color=GAS[gas], width=1.8)
        dot(c, f(1000, 100 * at_rest(1000.0)[2][gas]), GAS[gas])
        c.text(f(*at), tex(gas), color=GAS[gas])

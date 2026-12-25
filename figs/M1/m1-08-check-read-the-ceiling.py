"""M1, Chapter 8, fig:cei-check-read. The free monomer of an invented monomer against temperature."""

from _m1_08 import FULL, ONE, R, figure, graph, math, page

HEAT, LOSS, LIQUID = -60000, -110, 9.0
WIDE = 0.85 * FULL


def conc(t):
    return LIQUID * math.exp(HEAT / (R * (t + 273.15)) - LOSS / R)


assert abs(HEAT / (LOSS + R * math.log(0.1 / LIQUID)) - 273.15 - 134) < 0.5


@figure("m1-08-check-read-the-ceiling", size=(WIDE, 2.6), kind="graph",
        alt="Free monomer in moles per litre, in steps of ten, against temperature from 0 to 300 degrees Celsius. The line climbs from about one ten-thousandth at 20 degrees over 0.01 at 87 degrees and 0.1 at 134 degrees to 9 at 272 degrees.")
def f(c):
    page(c, WIDE, 2.6)
    g = graph(c, (0, 300), (-5, 1.2), (1.6, 1.15, 2.54 * WIDE - 0.4, 5.95), [0, 50, 100, 150, 200, 250, 300], [-5, -4, -3, -2, -1, 0, 1],
              "temperature, °C", "free monomer, mol/L", yl=["$10^{-5}$", "$10^{-4}$", "0.001", "0.01", "0.1", "1", "10"])
    c.path([g(t, math.log10(conc(t))) for t in range(2, 273, 5)], color=ONE, width=1.9)

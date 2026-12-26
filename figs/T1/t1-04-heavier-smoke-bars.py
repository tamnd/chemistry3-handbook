"""T1, Chapter 4, Section 1. fig:rxb-heavier-smoke-bars. Masses in and out for one kilogram of methane."""

from _t1 import page, words
from _t1_04 import COAL, MASS, WATER, block, mass, same

from chb.figlib import FULL, figure

H = 2.7
N = 1000 / 16.043
IN, OUT = {"CH4": N, "O2": 2 * N}, {"CO2": N, "H2O": 2 * N}
same(IN, OUT)
FUEL, OXY, CO2, WAT = (mass({s: n}) / 1000 for s, n in (*IN.items(), *OUT.items()))
CARBON, HYDRO = N * 12.011 / 1000, 4 * N * 1.008 / 1000
assert [round(v, 2) for v in (FUEL, OXY, CO2, WAT, CARBON, HYDRO)] == [1.0, 3.99, 2.74, 2.25, 0.75, 0.25]
FROM_AIR = "#64748B"


@figure("t1-04-heavier-smoke-bars", size=(FULL, H), kind="graph",
        alt="Two bars of the same length. Above, what goes in: 1.00 kilogram of methane and a dark part, 3.99 kilograms of oxygen. Below, what comes out: 2.74 kilograms of carbon dioxide, of which 0.75 is carbon and 2.00 is dark, from the air, and 2.25 kilograms of water, of which 0.25 is hydrogen and 2.00 is dark.")
def way(c):
    page(c, FULL, H)
    k = 10.6 / (FUEL + OXY)
    x0, h = 1.7, 1.05
    fuel = "#0F766E"

    def bar(y, parts):
        x = x0
        for v, colour, share, text in parts:
            block(c, x, y, x + v * k, y + h, colour, share)
            if v > 0.3:
                words(c, x + v * k / 2, y + h / 2, text)
            else:
                words(c, x + v * k / 2, y + h + 0.28, text)
            x += v * k

    bar(4.6, ((FUEL, fuel, 0.7, "1.00"), (OXY, FROM_AIR, 0.3, "3.99")))
    bar(1.75, ((CARBON, fuel, 0.7, "0.75"), (CO2 - CARBON, FROM_AIR, 0.3, "2.00"), (HYDRO, fuel, 0.7, "0.25"), (WAT - HYDRO, FROM_AIR, 0.3, "2.00")))
    words(c, x0 - 0.2, 5.12, "in, kg", pos="left")
    words(c, x0 - 0.2, 2.27, "out, kg", pos="left")
    words(c, x0 + FUEL * k / 2, 6.0, "methane")
    words(c, x0 + (FUEL + OXY / 2) * k, 6.0, "oxygen from the air")
    for a, b, t in ((0, CO2, "carbon dioxide, 2.74"), (CO2, CO2 + WAT, "water, 2.25")):
        c.brace((x0 + b * k - 0.05, 1.6), (x0 + a * k + 0.05, 1.6))
        words(c, x0 + (a + b) * k / 2, 0.95, t)
    c.segment((x0, 4.5), (x0, 2.9), color="muted", width=0.6, dash="dashed")
    c.segment((x0 + 10.6, 4.5), (x0 + 10.6, 2.9), color="muted", width=0.6, dash="dashed")
    words(c, x0 + 5.3, 3.7, "the same length: 4.99 kg on both sides", colour="mutedtext")

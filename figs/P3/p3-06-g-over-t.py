"""P3, Chapter 6, fig:gib-g-over-t. The Gibbs energy of evaporation over T against 1/T, from vapour pressures."""

import math

from _p3_06 import GREY, HEAT, R, dot, page, ph, say

from chb.figlib import FULL, figure

H = 3.0
BAR = {0: 0.0061121, 25: 0.031698, 50: 0.12352, 75: 0.38597, 100: 1.0142}          # vapour pressures, IAPWS-95
P = [(1000 / (t + 273.15), -R * math.log(b)) for t, b in BAR.items()]
assert [round(y, 1) for _, y in P] == [42.4, 28.7, 17.4, 7.9, -0.1]
n, mx, my = 5, sum(x for x, _ in P) / 5, sum(y for _, y in P) / 5
SLOPE = sum((x - mx) * (y - my) for x, y in P) / sum((x - mx) ** 2 for x, _ in P)    # kJ/mol
assert round(SLOPE) == 43


@figure("p3-06-g-over-t", size=(FULL, H), kind="graph",
        alt="Delta G over T against one thousand over T for water that becomes vapour. Five points climb from zero at 2.68, which is 100 degrees Celsius, to 42 joules per kelvin at 3.66, which is 0 degrees. A straight "
            "line runs close to all five. A triangle shows its slope, 43 kilojoules per mole.")
def line_of_heat(c):
    page(c, FULL, H)
    f = ph.Frame(c, (2.6, 3.8), (-5, 47), box=(1.3, 0.75, 10.0, 6.75))
    f.axes(r"1000\ \mathrm{K}/T", r"\Delta G^\circ/T", "", "J/K", xticks=(2.8, 3.0, 3.2, 3.4, 3.6), yticks=(0, 10, 20, 30, 40), over=0.25, grid=False)
    line = lambda x: my + SLOPE * (x - mx)
    f.curve(line, 2.63, 3.76, color=HEAT)
    for t, (x, y) in zip(BAR, P, strict=True):
        dot(c, f(x, y))
        assert abs(line(x) - y) < 0.7
        say(c, *f(x, y), f"{t} °C", "mutedtext", "above left" if t < 100 else "below right", gap=3)
    a, b = 3.0, 3.25
    lo = line(a)
    c.path([f(a, lo), f(b, lo), f(b, line(b))], color=GREY, width=0.8)
    say(c, *f(b, (lo + line(b)) / 2), r"the slope is $\Delta H^\circ$", HEAT, "right", gap=5)
    say(c, *f(b, (lo + line(b)) / 2 - 5.5), "about 43 kJ/mol", HEAT, "right", gap=5)

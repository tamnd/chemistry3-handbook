"""F2, Chapter 7, fig:cry-solvent-that-fits. Four invented curves of one solid in four liquids."""

from _f2_07 import GOOD, PUSH, STEEL

from chb.figlib import WIDE, figure
from chb.figlib import physics as ph

T = list(range(0, 81, 5))
CURVES = {"A": (lambda t: 21 + 0.05 * t, STEEL), "B": (lambda t: 0.6 + 0.012 * t, PUSH), "C": (lambda t: 0.9 * (26 / 0.9) ** (t / 80), GOOD), "D": (lambda t: 8.0 * 2.1 ** (t / 80), "#8A5A00")}
assert 0.47 < 1 / 2.1 < 0.5 and round(CURVES["C"][0](80)) == 26


@figure("f2-07-solvent-that-fits", size=(WIDE, 2.7), kind="graph",
        alt="Four curves of one solid from 0 to 80 degrees. A is high and almost flat, near 21 to 25 grams. B lies near zero from end to end. C begins at 1 gram and climbs steeply to 26 grams. "
            "D begins at 8 grams and climbs to 17.")
def fits(c):
    c.view(-1.2, 13.6, -1.35, 7.6)
    f = ph.Frame(c, (0, 80), (0, 30), box=(0, 0, 12.0, 6.6))
    f.axes("", "", xticks=range(0, 81, 20), yticks=range(0, 31, 10), grid=True, over=(0.3, 0.3))
    for name, (g, colour) in CURVES.items():
        f.curve((T, [g(t) for t in T]), color=colour)
        c.text(f(80, g(80) + (1.1 if name == "C" else -0.7 if name == "A" else 0)), name, pos="right", gap=5, color=colour, size="large")
    c.text((0.15, 7.15), "g in 100 g of the liquid (invented)", pos="right", gap=0, size="small")
    c.text((12.0, -1.05), "temperature in °C", pos="left", gap=0, size="small")

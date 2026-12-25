"""P6, Chapter 7, fig:keq-bodenstein. Eleven constants of 1899 and two computed lines."""

from _p6_07 import BULBS, FACTOR, FULL, GREY, curve, dots, graph, k_hi, page, words

from chb.figlib import figure


@figure("p6-07-hi-against-bodenstein", size=(FULL, 2.8), kind="graph",
        alt="Temperature from 270 to 520 degrees Celsius, constant from 30 to 100. Eleven points fall from 84.5 at 283 degrees to 39.8 at 508. "
            "A solid line, the full sums, falls from 91.7 to 43.7 and passes near the middle points. A broken line, the short formulas, lies "
            "above it.")
def f(c):
    page(c, FULL, 2.8)
    g = graph(c, (1.6, 1.35, 12.9, 6.2), (270, 520), (30, 100), [300, 350, 400, 450, 500], [40, 60, 80, 100], "temperature / °C", "$K$")
    curve(c, g, lambda t: k_hi(t + 273.15, 0), 276, 515, GREY, "short formulas", (345, 80), dash="dashed", width=1.2)
    curve(c, g, lambda t: k_hi(t + 273.15), 276, 515, FACTOR, "full sums", (446, 57), width=1.8)
    dots(c, g, BULBS)
    words(c, *g(300, 70), "measured in 1899", pos="center")

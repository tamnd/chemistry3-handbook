"""P6, Chapter 14, fig:top-rates-1899. The nine rate constants of Bodenstein against the temperature."""

from _p6_14 import ENERGY, FULL, graph, IODIDE, log10, measured, page, words

from chb.figlib import figure


@figure("p6-14-rates-of-1899", size=(FULL, 2.8), kind="graph",
        alt="Nine filled dots on a scale of powers of ten from a tenth of a millionth to a tenth, against the temperature from 280 to "
        "510 degrees. They rise from 0.00000018 to 0.020 litres per mole and second.")
def f(c):
    page(c, FULL, 2.8)
    g = graph(c, (1.8, 1.35, 12.6, 6.1), (270, 520), (-7, -1), (300, 350, 400, 450, 500), range(-7, 0), "temperature in °C",
              "$k_\\mathrm{r}$ in L/(mol s)", yticklabels=[f"$10^{{{p}}}$" for p in range(-7, 0)])
    measured(c, [g(t - 273, log10(k)) for t, k in IODIDE], r=0.11)
    first, last = IODIDE[-1], IODIDE[0]
    assert f"{first[1]:.2g} {last[1]:.2g}" == "1.8e-07 0.02"
    x, y = g(283, log10(first[1]))
    words(c, x + 1.15, y + 0.12, "$1.8\\times10^{-7}$ at 283 °C", pos="right")
    x, y = g(508, log10(last[1]))
    words(c, x - 0.3, y + 0.05, "0.020 at 508 °C", pos="left")
    words(c, *g(425, -5.6), "110{,}000 times faster", pos="right", color=ENERGY)

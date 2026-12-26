"""I2, Chapter 6, fig:spn-cold. The susceptibility of a manganese salt between 15 and 290 K, with the curve C over T."""

from _i2_06 import C1, GREY, TWIN, frame, mark, molar, page, say
from chb.figlib import FULL, figure


@figure("i2-06-cold-is-stronger", size=(FULL, 2.4), aspect="auto", kind="graph",
        alt="A graph of the molar susceptibility of ammonium manganese sulfate against the temperature. Five measured points, from 0.296 at 15 K down to 0.015 at 290 K, lie on the curve 4.375 divided by the temperature.")
def cold_is_stronger(c):
    page(c, FULL, 2.4)
    g = frame(c, (0, 300), (0, 0.34), (1.5, 1.15, 9.6, 5.5))
    g.axes("", "", xticks=(0, 50, 100, 150, 200, 250, 300), yticks=(0, 0.1, 0.2, 0.3), over=0.2, grid=False)
    kelvin = [13 + 0.5 * k for k in range(575)]
    g.curve((kelvin, [C1 * 35 / k for k in kelvin]), color=GREY)
    for k, x in molar(TWIN["Mn"]):
        mark(c, g(k, x), "Mn", 0.12)
    say(c, 5.5, 0.3, "temperature in K", hue="muted")
    c.label((1.5, 5.95), r"\chi_\mathrm{m}\ \mathrm{in\ cm^3/mol}", pos="right", gap=0, color="muted")
    k, x = molar(TWIN["Mn"])[0]
    say(c, g(k, x)[0] + 0.3, g(k, x)[1], f"{k:.1f} K: {x:.3f}", pos="right", small=True)
    k, x = molar(TWIN["Mn"])[-1]
    say(c, g(k, x)[0], g(k, x)[1] + 0.45, f"{k:.1f} K: {x:.3f}", small=True)
    c.label((g(100, 0.09)[0], g(100, 0.09)[1]), r"\frac{4.375}{T}", pos="center", gap=0, color=GREY)
    mark(c, (10.2, 4.6), "Mn", 0.12)
    c.label((10.45, 4.6), r"\mathrm{(NH_4)_2Mn(SO_4)_2}", pos="right", gap=0, size="footnotesize")
    c.label((10.45, 4.15), r"\mathrm{\cdot\,6H_2O}", pos="right", gap=0, size="footnotesize")

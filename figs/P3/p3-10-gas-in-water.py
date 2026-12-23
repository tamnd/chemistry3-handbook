"""P3, Chapter 10, fig:mix-gas-in-water. Oxygen, nitrogen and carbon dioxide in water against the temperature."""

from _p3 import page
from _p3_10 import FIRST, HENRY, SECOND, henry, pl

from chb.figlib import FULL, figure

H = 3.3
TEMPS = tuple(range(0, 41, 10))


@figure("p3-10-gas-in-water", size=(FULL, H), kind="graph",
        alt="Millimoles of gas in 1 kilogram of water at 1 bar of that gas, from 0 to 40 degrees Celsius. On the upper scale "
            "carbon dioxide falls from 73 to 24. On the lower scale oxygen falls from 2.2 to 1.0 and nitrogen from 1.0 to 0.5.")
def gas_in_water(c):
    page(c, FULL, H)
    up = pl.Frame(c, (0, 40), (0, 80), box=(1.4, 4.75, 10.4, 7.4))
    up.axes("", "", xticks=TEMPS, yticks=(0, 20, 40, 60, 80), xticklabels=[""] * 5)
    low = pl.Frame(c, (0, 40), (0, 2.5), box=(1.4, 0.9, 10.4, 4.0))
    low.axes(r"\theta", "", "°C", "", xticks=TEMPS, yticks=(0, 0.5, 1, 1.5, 2, 2.5))
    c.text((1.6, 7.85), "millimoles in 1 kg of water, at 1 bar of the gas", pos="right")
    for f, gas, colour, dash, words in ((up, "CO2", HENRY, "solid", r"$\mathrm{CO_2}$"), (low, "O2", FIRST, "solid", r"$\mathrm{O_2}$"),
                                        (low, "N2", SECOND, "dashed", r"$\mathrm{N_2}$")):
        f.curve(lambda t, g=gas: 1000 * henry(g, t), 0, 40, color=colour, dash=dash)
        c.points(f.pts((5, 25), [1000 * henry(gas, t) for t in (5, 25)]), r=2.2, color=colour)
        c.text(f(40, 1000 * henry(gas, 40)) + (0.15, 0), words, pos="right", color=colour)
        for t in (5, 25):
            v = 1000 * henry(gas, t)
            c.text(f(t, v) + (0.05, 0.08), f"{v:.0f}" if v > 10 else f"{v:.2f}", pos="above right", color=colour, size="footnotesize")

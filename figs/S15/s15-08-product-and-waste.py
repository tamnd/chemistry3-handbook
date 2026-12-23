"""S15, Chapter 8, fig:yld-product-and-waste. What goes in for 100 g of iron, and what is not iron at the end."""

from _s15 import STRUT, WATER, page
from _s15_08 import M, MADE, OTHER, lying

from chb.figlib import FULL, figure

CO2, H2O = (300 * M[s] / (2 * M["Fe"]) for s in ("CO2", "H2O"))
assert f"{CO2:.1f} {H2O:.1f} {100 + CO2:.1f} {100 + H2O:.1f}" == "118.2 48.4 218.2 148.4"
K = 0.0485                                        # cm on the page for 1 g


@figure("s15-08-product-and-waste", size=(FULL, 1.75), kind="graph",
        alt="Two bars in the same measure. With CO: 100 g of iron and 118.2 g of CO2, together 218.2 g go in. With H2: 100 g of iron and 48.4 g of water, together 148.4 g go in. The parts of iron are equally long.")
def f(c):
    page(c, FULL, 1.75)
    c.text((2.3 + 50 * K, 4.15), STRUT + "iron", color=MADE, size="large")
    for y, gas, words, rest, colour in ((2.75, "CO", r"118.2 g of CO$_2$", CO2, OTHER), (0.85, r"H$_2$", "48.4 g of water", H2O, WATER)):
        c.text((1.15, y + 0.5), STRUT + "with " + gas, size="large")
        end = lying(c, 2.3, y, 1.0, [(100, MADE, "100 g of iron"), (rest, colour, words)], K)[-1]
        c.path([(2.3, y - 0.1), (2.3, y - 0.22), (end, y - 0.22), (end, y - 0.1)], color="muted", width=0.8)
        c.text(((2.3 + end) / 2, y - 0.47), STRUT + f"{100 + rest:.1f} g go in", color="mutedtext")

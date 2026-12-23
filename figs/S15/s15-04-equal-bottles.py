"""S15, Chapter 4, fig:kar-equal-bottles. Two equal bottles with eight molecules each: H2 and CO2."""

from _s15 import page
from _s15_04 import D, RHO, bottle, words

from chb.figlib import FULL, figure
from chb.figlib import chem as ch

assert round(D["CO2"]) == 22


@figure("s15-04-equal-bottles", size=(0.95 * FULL, 2.45), kind="particles",
        alt="Two closed bottles of one size, each with eight molecules. Left hydrogen, H2: one litre has 0.0813 g. Right carbon dioxide, CO2: one litre has 1.784 g.")
def bottles(c):
    page(c, 0.95 * FULL, 2.45)
    for x, g, name in ((3.3, "H2", "hydrogen"), (9.5, "CO2", "carbon dioxide")):
        bottle(c, x, 1.55, 3.6, 4.5, {g: 8}, seed=9, r=0.22)
        c.label((x, 1.05), r"8\ " + ch.tex(g), pos="center")
        words(c, x, 0.45, f"1 L of {name}: {RHO[g]:.4f} g".replace("1.7842", "1.784"))

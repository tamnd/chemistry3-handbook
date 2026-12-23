"""S15, Chapter 6, fig:lou-three-views-soda. Baking soda in vinegar in the three views."""

from _s15 import MARK, open_cup
from _s15_06 import SHAPES, eq, fm

from chb.figlib import FULL, figure
from chb.figlib import chem as ch

eq("NaHCO3 + CH3COOH -> CH3COONa + H2O + CO2")
FOAM = [(1.9, 4.2), (2.8, 4.5), (3.7, 4.3), (4.6, 4.6), (5.5, 4.3), (6.4, 4.5), (7.3, 4.3), (8.0, 4.4), (2.3, 5.1), (3.3, 5.3), (4.3, 5.4), (5.2, 5.2), (6.1, 5.4), (7.0, 5.2), (7.7, 5.1)]


@figure("s15-06-three-views-soda", size=(FULL, 2.5), panels=3, kind="three-views",
        alt="Soda and vinegar in three views. What you see: an open cup with a liquid and foam. What the particles do: a sodium ion with the sign plus, a hydrogencarbonate ion with the sign minus and a molecule of acetic acid become a sodium ion, "
            "an acetate ion, a molecule of water and a molecule of carbon dioxide. What the symbols say: NaHCO3 plus CH3COOH to CH3COONa plus H2O plus CO2, one for one.")
def views(see, do, symbols):
    ch.three_views(see, do, symbols, height=9.0)
    open_cup(see, 5.0, 1.8, w=8.0, h=4.4, level=0.5)
    for k, (x, y) in enumerate(FOAM):
        see.circle((x, y), 0.36 + 0.07 * (k % 3), n=24, width=0.6, fill="white")
    see.text((5.0, 7.6), "it foams", pos="center")
    see.text((5.0, 0.9), "soda in vinegar", pos="center")
    for x, y, s in ((1.3, 7.3, "Na+"), (4.0, 7.2, "HCO3-"), (7.7, 7.2, "CH3COOH"), (1.3, 2.0, "Na+"), (4.2, 2.0, "CH3COO-"), (8.0, 3.1, "H2O"), (8.0, 1.2, "CO2")):
        ch.molecule(do, (x, y), s, r=0.82 if s == "Na+" else 0.6, show="symbol" if s == "Na+" else "mark", shapes=SHAPES)
    for x, y in ((5.55, 8.1), (6.35, 2.05)):
        do.label((x, y), "-", pos="center", size="large")
    do.arrow((5.0, 5.3), (5.0, 4.1), color=MARK, width=1.4)
    for k, t in enumerate((fm("NaHCO3") + " + " + fm("CH3COOH"), r"\downarrow", fm("CH3COONa") + " + " + fm("H2O"), r"{} + " + fm("CO2"))):
        symbols.label((5.0, 7.8 - 1.35 * k), t, pos="center")
    symbols.text((5.0, 1.9), "one for one,", pos="center")
    symbols.text((5.0, 0.9), "and one of each", pos="center")

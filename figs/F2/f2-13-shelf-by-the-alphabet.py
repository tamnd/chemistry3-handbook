"""F2, Chapter 13, fig:was-abc. Ten bottles from A to Z, and one gap where the neighbours must part."""

from _f2_01 import HOT
from _f2_13_store import SOLIDS, TEN, bottle, pot, words
from _f2_ghs import pictogram

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("f2-13-shelf-by-the-alphabet", size=(FULL, 2.2), kind="drawing",
        alt="Ten bottles on one board in the order of the alphabet, with pictograms below. Acetic acid: flame and corrosion. Acetone: flame. Ammonia solution: corrosion. Copper "
            "sulfate: corrosion. Hexane: flame. Hydrogen peroxide: flame over circle and corrosion. Nitric acid: flame over circle and corrosion. Phosphoric acid: corrosion. Sodium "
            "chloride: none. Sodium hydroxide: corrosion. The gap between hexane and hydrogen peroxide is marked: these two must part.")
def shelf(c):
    c.view(0, 13.4, 0, 4.8)
    c.polygon([(0.05, 2.0), (13.35, 2.0), (13.35, 2.14), (0.05, 2.14)], fill="#CDB68E", color=None)
    for i, (name, colour, codes) in enumerate(TEN):
        x = 0.75 + 1.322 * i
        (pot if any(n in SOLIDS for n in name) else bottle)(c, x, 2.15, name, colour)
        for k, code in enumerate(codes):
            pictogram(c, x + (0 if len(codes) == 1 else 0.31 * (2 * k - 1)), 1.35, 0.4 if len(codes) == 1 else 0.33, code)
    x = 0.75 + 1.322 * 4.5
    c.segment((x, 0.72), (x, 4.15), color=HOT, width=1.6, dash="dashed")
    words(c, x, 0.42, "these two must part", color=HOT)
    words(c, 0.1, 4.55, "A", size="small", color="muted")
    words(c, 13.25, 4.55, "Z", size="small", color="muted")
    c.arrow((0.4, 4.55), (12.95, 4.55), color="muted", width=0.8)

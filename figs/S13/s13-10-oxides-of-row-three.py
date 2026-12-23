"""S13, Chapter 10, fig:tre-oxides-of-row-three. The highest oxides of row 3, what water makes of them, and the colour of the cabbage."""

from _s13 import page, tile
from _s13_10 import JUICE, cup, kind

from chb.figlib import FULL, figure

COLOURS = "real"
# formula, what is in the water afterwards, a pH for the shade (13 strong base, 9 as LibreTexts gives it, 7 nothing dissolved, 1 acid)
OXIDES = {"Na": ("Na_2O", "NaOH", 13), "Mg": ("MgO", "Mg(OH)_2", 9), "Al": ("Al_2O_3", None, 7), "Si": ("SiO_2", None, 7),
          "P": ("P_2O_5", "H_3PO_4", 1), "S": ("SO_3", "H_2SO_4", 1), "Cl": ("Cl_2O_7", "HClO_4", 1)}


@figure("s13-10-oxides-of-row-three", size=(FULL, 2.75), kind="drawing",
        alt="Seven columns, one for each element of row 3 from sodium to chlorine. Upper line: the cards of the elements, three metals, silicon between, three "
            "non-metals. Then the oxides Na2O, MgO, Al2O3, SiO2, P2O5, SO3, Cl2O7. Then what forms in water: NaOH, Mg(OH)2, nothing, nothing, H3PO4, H2SO4, "
            "HClO4. Lowest, cups of cabbage juice: yellow, blue green, blue, blue, red, red, red.")
def oxides(c):
    page(c, FULL, 2.75)
    for i, (s, (oxide, made, ph)) in enumerate(OXIDES.items()):
        x = 2.35 + 1.75 * i
        tile(c, x - 0.5, 5.75, s, kind(s), w=1.0, h=1.0)
        c.label((x, 5.05), rf"\mathrm{{{oxide}}}", pos="center")
        c.arrow((x, 4.7), (x, 4.15), color="muted", width=0.7)
        if made:
            c.label((x, 3.8), rf"\mathrm{{{made}}}", pos="center")
        else:
            c.text((x, 3.8), "nothing", pos="center", color="mutedtext")
        cup(c, x - 0.5, 1.35, 1.0, 1.7, JUICE[ph], strong=0.1)
    for y, words in ((5.05, "oxide"), (3.8, "in water"), (2.0, "cabbage")):
        c.text((0.15, y), words, pos="right", color="mutedtext")
    for x0, x1, words in ((1.75, 4.6, "base"), (5.25, 8.1, "does not dissolve"), (8.75, 13.35, "acid")):
        c.segment((x0, 0.95), (x1, 0.95), width=0.9)
        c.text(((x0 + x1) / 2, 0.5), words, pos="center")

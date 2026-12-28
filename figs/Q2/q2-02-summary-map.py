"""Q2, Chapter 2, fig:lev-summary. The map with five places. Data: data/Q2/methods-15."""
from _q2_02 import COLOUR, FULL, INK, STRUT, card, figure, level, lines, page, tint
from _q2_02_shop import clock, shop, two

PLACES = ((("HF", "sto-3g"), 1.35, 1.05, "practice"), (("PBE", "def2-tzvp"), 5.35, 2.35, "structures"), (("B3LYP-D4", "def2-tzvp"), 5.35, 3.95, "reactions, passes"),
          (("MP2", "cc-pvtz"), 9.4, 4.6, "small molecules"), (("CCSD(T)", "cc-pvtz"), 9.4, 6.2, "a test of the others"))


@figure("q2-02-summary-map", size=(FULL, 3.1), kind="drawing",
        alt="A map. To the right go the sets from small to large, upwards the methods from HF to CCSD(T). Five cards lie on it: HF/STO-3G at the lower left, PBE and B3LYP-D4 in def2-TZVP in the middle, "
            "MP2 and CCSD(T) in cc-pVTZ at the right. Each card has a time for ethanol, a mean size of the error and a use.")
def summary(c):
    page(c, FULL, 3.1)
    b = shop()
    c.arrow((1.0, 0.65), (13.3, 0.65), color=INK, width=1.2)
    c.arrow((1.0, 0.65), (1.0, 7.75), color=INK, width=1.2)
    c.text((7.2, 0.25), STRUT + "out of which functions: a larger set")
    c.text((1.2, 7.6), STRUT + "how electrons feel each other", pos="right", gap=0)
    for key, x, y, use in PLACES:
        colour = COLOUR[key[0]]
        card(c, x, y, x + 3.75, y + 1.42, color=colour, fill=tint(colour, 0.9), width=1.0)
        lines(c, x + 1.87, y + 1.13, level(*key), clock(b[key]["ethanol"]) + ", ± " + two(b[key]["size"]) + " kJ/mol", use, step=0.43, size="small")
    lines(c, 1.35, 6.6, "time of one energy of ethanol,", "mean size of the error", "for fifteen reactions", pos="right", size="small", color="muted")

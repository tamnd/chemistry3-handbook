"""Q2, Chapter 2, fig:lev-summary. The map with six places. Data: data/Q2/many-levels."""
from _q2_02 import COLOUR, FULL, INK, STRUT, card, figure, level, lines, page, tint
from _q2_02_shop import shop, twice, two

PLACES = ((("HF", "STO-3G"), 1.3, 0.9, "practice"), (("CCSD(T)", "cc-pVDZ"), 5.3, 5.55, "a dear method wasted"), (("PBE", "cc-pVTZ"), 9.3, 0.9, "structures"),
          (("wB97X-D", "cc-pVTZ"), 9.3, 2.45, "reactions, passes"), (("MP2", "cc-pVTZ"), 9.3, 4.0, "small molecules"), (("CCSD(T)", "cc-pVTZ"), 9.3, 5.55, "a test of the others"))


@figure("q2-02-summary-map", size=(FULL, 3.0), kind="drawing",
        alt="A map. To the right go the sets from small to large, upwards the methods from HF to CCSD(T). Six cards lie on it: HF/STO-3G at the lower left, CCSD(T)/cc-pVDZ at the top in the middle, and at the right side "
            "PBE, wB97X-D, MP2 and CCSD(T) in cc-pVTZ, one over the other. Each card has a price for twice the size, a mean size of the error and a use.")
def summary(c):
    page(c, FULL, 3.0)
    b = shop()
    c.arrow((1.0, 0.65), (13.3, 0.65), color=INK, width=1.2)
    c.arrow((1.0, 0.65), (1.0, 7.5), color=INK, width=1.2)
    c.text((7.2, 0.25), STRUT + "out of which functions: a larger set")
    c.text((1.2, 7.35), STRUT + "how electrons feel each other", pos="right", gap=0)
    for key, x, y, use in PLACES:
        colour = COLOUR[key[0]]
        card(c, x, y, x + 3.8, y + 1.42, color=colour, fill=tint(colour, 0.9), width=1.0)
        lines(c, x + 1.9, y + 1.13, level(*key), twice(b[key]) + ", ± " + two(b[key]["size"]) + " kJ/mol", use, step=0.43, size="small")
    lines(c, 1.3, 4.7, "what a molecule of twice", "the size costs, and the", "mean size of the error", "for fifteen reactions", pos="right", size="small", color="muted")

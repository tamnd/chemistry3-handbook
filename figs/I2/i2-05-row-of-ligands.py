"""I2, Chapter 5, fig:hue-row. The gaps of four metals, each with its ligands on one line."""

from _i2_05 import digits, formula, page
from _i2_complex import HUE
from _i2_numbers import GAP
from chb.figlib import FULL, figure

ROWS = (("[CrX_6], Cr(III)", (("Cl", "[CrCl6]3-", 1), ("F", "[CrF6]3-", -1), ("H2O", "[Cr(H2O)6]3+", 1), ("NH3", "[Cr(NH3)6]3+", -1), ("en", "[Cr(en)3]3+", 1), ("CN", "[Cr(CN)6]3-", 1))),
        ("[CoX_6], Co(III)", (("F", "[CoF6]3-", 1), ("NH3", "[Co(NH3)6]3+", 1), ("CN", "[Co(CN)6]3-", 1))),
        ("[NiX_6], Ni(II)", (("H2O", "[Ni(H2O)6]2+", 1), ("NH3", "[Ni(NH3)6]2+", -1), ("en", "[Ni(en)3]2+", 1))),
        ("[CoX_4], Co(II)", (("I", "[CoI4]2-", 1), ("Br", "[CoBr4]2-", -1), ("Cl", "[CoCl4]2-", 1))))
WORD = {"H2O": "H_2O", "NH3": "NH_3", "CN": "CN^-", "Cl": "Cl^-", "F": "F^-", "Br": "Br^-", "I": "I^-", "en": "en"}


@figure("i2-05-row-of-ligands", size=(FULL, 3.2), aspect="auto", kind="graph",
        alt="Four lines above one axis of the gap from 0 to 36,000 per centimetre. Chromium(III): chloride 13,000, fluoride 16,050, water 17,400, ammonia 21,500, en 21,600, cyanide 26,600. "
            "Cobalt(III): fluoride 13,000, ammonia 22,900, cyanide 34,800. Nickel(II): water 8500, ammonia 10,750, en 11,200. Cobalt(II) with four ligands: iodide 2700, bromide "
            "2900, chloride 3300.")
def row_of_ligands(c):
    page(c, FULL, 3.2)
    x = lambda v: 2.9 + 10.0 * v / 36000
    for v in range(0, 36001, 6000):
        c.segment((x(v), 1.25), (x(v), 7.9), color="light", width=0.7)
        c.text((x(v), 0.85), r"\strut " + digits(v), gap=0)
    c.segment((x(0), 1.25), (x(36000), 1.25), width=1.0)
    c.text((x(18000), 0.3), r"\strut gap in cm$^{-1}$", gap=0, color="muted")
    for k, (name, ligands) in enumerate(ROWS):
        y = 6.95 - 1.55 * k
        c.segment((x(0), y), (x(36000), y), color="muted", width=0.8)
        c.text((2.7, y), r"\strut " + formula(name.split(", ")[1]) + (", four" if "4" in name else ", six"), pos="left", gap=0)
        for word, key, side in ligands:
            hue = HUE.get(word, HUE["N"])
            at = (x(GAP[key][0]), y)
            c.circle(at, 0.1, fill=hue, color=hue)
            aside = {("I", 3): -0.17, ("Cl", 3): 0.2}.get((word, k), 0.0)
            c.label((at[0] + aside, y + 0.42 * side), rf"\mathrm{{{WORD[word]}}}", pos="center", gap=0, color=hue)

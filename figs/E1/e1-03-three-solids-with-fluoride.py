"""E1, Chapter 3, fig:tee-solids. Three solids of calcium with their formulas and their share of fluoride."""

from _e1 import page, tint
from _e1_03 import CALCIUM, FLUORIDE, STRUT

from chb.figlib import FULL, figure

CA, P, O, H, F = 40.078, 30.974, 15.999, 1.008, 18.998
CAF2 = 2 * F / (CA + 2 * F)
FAP = F / (5 * CA + 3 * (P + 4 * O) + F)
assert (round(100 * CAF2, 1), round(100 * FAP, 1)) == (48.7, 3.8)
ROWS = (("hydroxyapatite", r"\mathrm{Ca_5(PO_4)_3OH}", "nearly the mineral of a tooth", 0.0), ("fluorapatite", r"\mathrm{Ca_5(PO_4)_3F}", "the teeth of sharks", FAP),
        ("calcium fluoride", r"\mathrm{CaF_2}", "perhaps on the eggshell", CAF2))


@figure("e1-03-three-solids-with-fluoride", size=(FULL, 1.85), kind="drawing",
        alt="A table with three solids. Hydroxyapatite has no fluoride, fluorapatite has 3.8 percent of its mass, and calcium fluoride has 48.7 percent.")
def solids(c):
    page(c, FULL, 1.85)
    for x, t in ((0.3, "solid"), (3.5, "formula"), (6.5, "where"), (11.0, "fluoride")):
        c.text((x, 4.3), STRUT + t, pos="right", gap=0, color="mutedtext")
    c.segment((0.2, 3.95), (13.2, 3.95), color="ink", width=0.8)
    for k, (name, formula, where, share) in enumerate(ROWS):
        y = 3.4 - 1.12 * k
        c.text((0.3, y), STRUT + name, pos="right", gap=0)
        c.label((3.5, y), formula, pos="right", gap=0)
        c.text((6.5, y), STRUT + where, pos="right", gap=0)
        c.rounded_rect(11.0, y - 0.42, 13.1, y - 0.27, 0.03, color="light", width=0.4, fill=tint(CALCIUM, 0.75))
        if share:
            c.rounded_rect(11.0, y - 0.42, 11.0 + 2.1 * share, y - 0.27, 0.03, color=FLUORIDE, width=0.4, fill=FLUORIDE)
        c.text((11.0, y + 0.05), STRUT + (f"{100 * share:.1f} \\%" if share else "none"), pos="right", gap=0)
        c.segment((0.2, y - 0.6), (13.2, y - 0.6), color="light", width=0.5)

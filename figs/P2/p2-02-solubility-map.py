"""P2, Chapter 2, fig:sol-solubility-map. Grams of 25 salts that dissolve in 100 g of water, from the records of PubChem."""

from _p2_02 import SOLID, tint

from chb.figlib import FULL, figure
from chb.figlib import chem as ch

CATIONS = ("Na+", "K+", "Mg^2+", "Ca^2+", "Ba^2+")
ANIONS = (("NO3-", "nitrate"), ("Cl-", "chloride"), ("SO4^2-", "sulfate"), ("CO3^2-", "carbonate"), ("OH-", "hydroxide"))
# g in 100 g of water, or in 100 mL where the record says so; 18 to 30 °C
GRAMS = {"Na+": ("91.2", "36.0", "28.1", "30.7", "109"), "K+": ("38.3", "35.5", "12", "111", "121"),
         "Mg^2+": ("71.2", "54.6", "36", "0.0106", "0.0009"), "Ca^2+": ("121", "81.3", "0.209", "0.001", "0.160"),
         "Ba^2+": ("10.3", "37.0", "0.00031", "0.0014", "4.91")}
HIGH, LOW = 1.0, 0.1


def level(g):
    return 2 if float(g) > HIGH else 1 if float(g) > LOW else 0


LEVELS = [level(g) for row in GRAMS.values() for g in row]
assert [LEVELS.count(k) for k in (2, 1, 0)] == [18, 2, 5]


@figure("p2-02-solubility-map", size=(FULL, 2.7), kind="drawing",
        alt="A table with five metal ions as rows and five anions as columns. Each cell has the grams that dissolve in "
            "100 g of water. All cells of sodium and potassium, and all nitrates and chlorides, are soluble. Barium "
            "sulfate, three carbonates and magnesium hydroxide are dark: less than a tenth of a gram. Calcium sulfate "
            "and calcium hydroxide lie between.")
def solubility_map(c):
    w, h = 3.3, 1.35
    fills = (tint(SOLID, 0.45), tint(SOLID, 0.78), "white")
    for i, m in enumerate(CATIONS):
        y = (4 - i) * h
        c.label((-0.3, y + h / 2), ch.tex(m), pos="left", gap=0)
        for j, g in enumerate(GRAMS[m]):
            k = level(g)
            c.path([(j * w, y), ((j + 1) * w, y), ((j + 1) * w, y + h), (j * w, y + h)], closed=True, color="muted",
                   width=0.5, fill=fills[k])
            c.label(((j + 0.5) * w, y + h / 2), g, pos="center")
    for j, (f, name) in enumerate(ANIONS):
        c.label(((j + 0.5) * w, 5 * h + 0.5), ch.tex(f), pos="center")
        c.label(((j + 0.5) * w, 5 * h + 1.35), f"\\text{{\\strut {name}}}", pos="center")
    for x, k, t in ((0.0, 2, "more than 1 g"), (5.8, 1, "0.1 g to 1 g"), (11.4, 0, "less than 0.1 g")):
        c.path([(x, -1.35), (x + 0.9, -1.35), (x + 0.9, -0.7), (x, -0.7)], closed=True, color="muted", width=0.5, fill=fills[k])
        c.text((x + 1.15, -1.03), t, pos="right", gap=0)

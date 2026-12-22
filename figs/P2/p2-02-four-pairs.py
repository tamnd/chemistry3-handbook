"""P2, Chapter 2, fig:sol-four-pairs. The four pairs that can form when two salts meet, as a two by two table of ions."""

from _p2_02 import MARK, ion, tint

from chb.figlib import FULL, figure
from chb.figlib import chem as ch

COLS, ROWS = ("SO4^2-", "CO3^2-"), ("Mg^2+", "Na+")
CELL = {("Mg^2+", "SO4^2-"): ("Epsom salt", "was dissolved before"), ("Na+", "CO3^2-"): ("washing soda", "was dissolved before"),
        ("Na+", "SO4^2-"): ("sodium sulfate", "28 g in 100 g of water"), ("Mg^2+", "CO3^2-"): ("magnesium carbonate", "0.01 g in 100 g of water")}
assert ch.conserved({"MgSO4": 1, "Na2CO3": 1}, {"MgCO3": 1, "Na2SO4": 1})


@figure("p2-02-four-pairs", size=(FULL, 1.95), kind="drawing",
        alt="A table with magnesium and sodium ions in the rows and sulfate and carbonate ions in the columns. Epsom salt and "
            "washing soda were dissolved before. Of sodium sulfate 28 grams dissolve in 100 grams of water. Magnesium "
            "carbonate, 0.01 grams, is marked as the one that falls out.")
def four_pairs(c):
    w, h = 9.6, 2.5
    for j, name in enumerate(COLS):
        ion(c, (2.6 + (j + 0.5) * w, 2 * h + 0.95), name)
        c.label((2.6 + (j + 0.5) * w + 1.0, 2 * h + 0.95), ch.tex(name), pos="right", gap=0)
    for i, name in enumerate(ROWS):
        y = (1.5 - i) * h
        ion(c, (1.7, y), name)
        c.label((1.0, y), ch.tex(name), pos="left", gap=0)
        for j, other in enumerate(COLS):
            x = 2.6 + j * w
            out = (name, other) == ("Mg^2+", "CO3^2-")
            one, two = CELL[name, other]
            c.path([(x + 0.1, y - h / 2 + 0.1), (x + w - 0.1, y - h / 2 + 0.1), (x + w - 0.1, y + h / 2 - 0.1), (x + 0.1, y + h / 2 - 0.1)],
                   closed=True, color=MARK if out else "muted", width=1.6 if out else 0.5, fill=tint(MARK, 0.85) if out else None)
            c.text((x + w / 2, y + 0.42), one)
            c.text((x + w / 2, y - 0.5), two, color="muted")

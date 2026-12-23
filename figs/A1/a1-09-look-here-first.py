"""A1, Chapter 9, fig:grv-look-here. The balance reads the solid; the formula says which part of it is the ion."""

from _a1 import strip
from _a1_09 import ANALYTE, STRUT, TITRANT, W, balance, go, heap, lines, page, tint

from chb.figlib import FULL, figure

H = 2.75
SOLID_G, SILVER_G = 9.62508, 7.24427
SHARE = (SOLID_G - SILVER_G) / SOLID_G
assert round(100 * SHARE, 1) == 24.7


@figure("a1-09-look-here-first", size=(FULL, H), aspect="auto", kind="drawing",
        alt="A strip of seven verbs with the word measure lit. Below it a balance with a white heap shows 9.62508 grams. An arrow leads from the heap to a bar: a quarter of it is chloride, "
            "three quarters are silver. Over the bar stands: the formula says this. Under the balance stands: the balance says this.")
def look(c):
    page(c, FULL, H)
    strip(c, 0.1, W - 0.4, 6.45, lit=("measure",))
    x = 3.3
    pan = balance(c, x, 1.4, "9.62508 g", 4.0)
    heap(c, x, pan, 2.1, 0.8)
    c.text((x, 0.75), STRUT + "\\textbf{the balance says this}")
    c.text((x, 0.28), STRUT + "one number for the whole solid", color="mutedtext")
    go(c, (x + 1.4, pan + 0.45), (7.1, pan + 0.45))
    x0, x1, y0, y1 = 7.4, 13.0, 2.35, 3.75
    m = x0 + SHARE * (x1 - x0)
    c.polygon([(x0, y0), (m, y0), (m, y1), (x0, y1)], fill=tint(ANALYTE, 0.55), color=ANALYTE, width=1.2)
    c.polygon([(m, y0), (x1, y0), (x1, y1), (m, y1)], fill=tint(TITRANT, 0.7), color=TITRANT, width=1.2)
    c.text(((x0 + m) / 2, 3.05), r"$\mathrm{Cl^-}$")
    c.text(((x1 + m) / 2, 3.05), r"$\mathrm{Ag^+}$")
    lines(c, (x0 + x1) / 2, 4.55, ("the ion you asked for", "is a part of it"), color="mutedtext")
    c.text(((x0 + x1) / 2, 0.75), STRUT + "\\textbf{the formula says this}")
    c.text(((x0 + x1) / 2, 0.28), STRUT + "one chloride for each silver", color="mutedtext")

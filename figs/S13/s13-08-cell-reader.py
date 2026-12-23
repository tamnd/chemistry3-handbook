"""S13, Chapter 8, fig:men-cell-reader. The cell of germanium with its parts."""

from _s13 import BETWEEN, page, tile
from _s13_cards import card
from _s13_tags import part

from chb.figlib import FULL, figure

GE = card("Ge")
assert (GE.Z, GE.period, GE.group) == (32, 4, 14)


@figure("s13-08-cell-reader", size=(FULL, 2.3), kind="drawing",
        alt="A large cell with 32 at the top, the symbol Ge, the name germanium and the number 72.63. Lines lead to the words: proton number, a whole "
            "number; symbol, the same in every language; name; mean mass of an atom in u; and the colour: between metal and non-metal.")
def cell(c):
    page(c, FULL, 2.3)
    x, y, w, h = 5.3, 0.45, 2.9, 4.9
    tile(c, x, y, "", "between", w=w, h=h)
    for t, dy, size in (("32", 4.05, "large"), (r"\mathrm{Ge}", 2.75, "Huge")):
        c.label((x + w / 2, y + dy), t, pos="center", size=size)
    c.text((x + w / 2, y + 1.55), "germanium")
    c.label((x + w / 2, y + 0.75), "72.63", pos="center")
    part(c, (6.95, 4.5), "proton number, a whole number", (8.9, 4.9), colour="#BE123C", gap=0.3)
    part(c, (7.35, 3.2), "symbol, the same in every language", (8.9, 3.3), colour="#1D4ED8", gap=0.3)
    part(c, (6.2, 1.2), "mean mass of an atom, in u", (4.6, 0.9), colour="#0F6868", gap=0.2)
    part(c, (5.75, 2.0), "name", (4.6, 2.4), colour="#B45309", gap=0.1)
    part(c, (8.2, 1.6), "colour: between metal", (8.9, 1.75), colour=BETWEEN, gap=0.05)
    c.text((8.9, 1.25), "and non-metal", pos="right", gap=2.5, color=BETWEEN)

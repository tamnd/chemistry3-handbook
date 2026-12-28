"""T4, Chapter 2, fig:fed-where-the-elements-come-from. The elements of a kitchen with the raw material that they come from."""

from _t4_02 import BACK, FILL, FULL, GREY, figure, page, split, words
from chb.figlib import ptable

KEY = (("air", "#7DD3E8", "N"), ("water, oil, gas", "#A9C1F0", "H"), ("oil, gas, coal, plants", "#9AA3AF", "C"), ("salt", "#C9B3F2", "Na Cl"), ("sulfur", "#F2D377", "S"),
       ("phosphate rock", "#F0AE8C", "P"), ("other ores and stones", "#D3B8A3", "F Mg Al Si K Ca Ti Cr Mn Fe Ni Cu Zn Sn"))
KITCHEN = {s: colour for _, colour, many in KEY for s in many.split()} | {"O": "#7DD3E8"}


@figure("t4-02-where-the-elements-come-from", size=(FULL, 2.95), kind="periodic-table",
        alt="The first five periods of the periodic table. Coloured are twenty-one elements of a kitchen. Nitrogen and oxygen come from air, sodium and chlorine from salt, carbon from oil, gas, coal and plants, "
            "sulfur and phosphorus from their own rocks, and fourteen others from ores and stones.")
def views(c):
    from chb.figlib import elements

    page(c, FULL, 2.95)
    w = 0.72
    for s in elements.SYMBOLS[:54]:
        gx, gy = ptable.cell(s)
        x, y = 0.3 + w * (gx - 1), 6.7 + w * gy
        lit = KITCHEN.get(s)
        c.polygon([(x, y), (x + w, y), (x + w, y + w), (x, y + w)], fill=lit, color=GREY, width=0.5, layer=BACK)
        words(c, x + w / 2, y + w / 2, s, colour="ink" if lit else "mutedtext")
    for i, (name, colour, _) in enumerate(KEY):
        x, y = 0.4 + 4.4 * (i % 3), 2.25 - 0.62 * (i // 3) - 0.2
        c.polygon([(x, y - 0.18), (x + 0.4, y - 0.18), (x + 0.4, y + 0.18), (x, y + 0.18)], fill=colour, color=GREY, width=0.5, layer=FILL)
        words(c, x + 0.55, y, name if name != "air" else "air (O also from water)", pos="right")

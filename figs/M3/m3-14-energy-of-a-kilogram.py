"""M3, Chapter 14, fig:las-energy-of-a-kilogram. Eleven materials on one line with powers of ten (embodied-energy)."""

from _m3_14 import (
    CERAMIC,
    COMPOSITE,
    FULL,
    METAL,
    POLYMER,
    WOOD,
    figure,
    log_axis,
    page,
    says,
    words,
)

ROWS = [("brick", 6.0, CERAMIC), ("timber", 8.5, WOOD), ("glass", 15, CERAMIC), ("steel", 20.1, METAL), ("PET", 33.8, POLYMER), ("copper", 42, METAL), ("stainless steel", 56.7, METAL),
        ("aluminium", 155, METAL), ("carbon fibre", 229, COMPOSITE), ("magnesium", 265, METAL), ("titanium", 703, METAL)]
FAMILY = ((WOOD, "wood"), (CERAMIC, "ceramic, glass"), (POLYMER, "polymer"), (METAL, "metal"), (COMPOSITE, "fibre"))


@figure("m3-14-energy-of-a-kilogram", size=(FULL, 3.35), kind="graph",
        alt="Dots on a line with powers of ten, in megajoules for one kilogram: brick 6, timber 8.5, glass 15, steel 20.1, PET 33.8, copper 42, stainless steel 56.7, aluminium 155, carbon fibre 229, magnesium 265, titanium 703.")
def kilogram(c):
    page(c, FULL, 3.35)
    at = log_axis(c, 3.3, 11.9, 1.4, 1, 1000, "energy behind one kilogram, in MJ", top=8.1)
    for k, (name, v, ink) in enumerate(ROWS):
        y = 7.85 - 0.585 * k
        words(c, 3.1, y, name, pos="left", gap=0, colour=ink)
        c.segment((3.3, y), (at(v), y), color=ink, width=0.9, dash="dotted")
        c.circle((at(v), y), 0.11, color="white", width=0.4, fill=ink)
        words(c, at(v) + 0.25, y, f"{v:g}" if v != 6 else "6.0", pos="right", gap=0, colour=ink)
    says(c, 13.2, 0.15, "counted, from several lists")

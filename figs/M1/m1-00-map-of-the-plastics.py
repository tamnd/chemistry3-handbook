"""M1, A map of the plastics, fig:m1-map-of-the-plastics. Eleven plastics: how each one is made, in which chapter, and what its solid pieces are like."""

from _m1_00 import GREY, PLASTICS, STRUT, WAYS, page

from chb.figlib import FULL, figure

ROW, TOP = 0.56, 5.95
COLS = {"steps": 5.0, "radical": 6.8, "metal": 8.5, "ring": 10.1}
SAYS = {"crystals": "with crystals", "glass": "a glass", "net": "a net"}


@figure("m1-00-map-of-the-plastics", size=(FULL, 2.95), kind="map",
        alt="A table with eleven rows. By steps: PET and nylon 6,6 in Chapter 4, and the glue with two parts in Chapter 6. With radicals: soft polyethylene, polystyrene and PVC in Chapter 7 and acrylic glass in Chapter 8. "
            "At a metal: stiff polyethylene and polypropylene in Chapter 11. From rings: nylon 6 and polylactide in Chapter 12. The last column: polystyrene, acrylic glass and PVC are a glass, the glue is a net, and all others can have crystals.")
def table(c):
    page(c, FULL, 2.95)
    for key, one, two, ink in WAYS:
        c.text((COLS[key], 7.1), STRUT + one, color=ink, gap=0)
        c.text((COLS[key], 6.63), STRUT + two, color=ink, gap=0)
    c.text((0.1, 6.63), STRUT + "plastic", pos="right", color="mutedtext", gap=0)
    c.text((13.36, 6.63), STRUT + "a piece is", pos="left", color="mutedtext", gap=0)
    inks = {key: ink for key, _, _, ink in WAYS}
    order = sorted(PLASTICS, key=lambda p: [key for key, *_ in WAYS].index(p[1]))
    for k, (name, way, chapter, solid) in enumerate(order):
        y = TOP - k * ROW
        c.segment((0.1, y + ROW / 2), (13.36, y + ROW / 2), color="muted", width=0.5)
        c.text((0.1, y), STRUT + name, pos="right", gap=0)
        c.circle((COLS[way], y), 0.225, fill=inks[way], color=inks[way], width=0.8)
        c.text((COLS[way], y), rf"\textbf{{{chapter}}}", size="small", color="white", gap=0)
        c.text((13.36, y), STRUT + SAYS[solid], pos="left", color="ink" if solid == "crystals" else GREY, gap=0)

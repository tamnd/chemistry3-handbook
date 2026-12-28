"""T2, Chapter 3, fig:cdc-ladder-of-conductivity. The table of the thermal conductivities on an axis in powers of ten."""

from _t2_03 import BACK, BRICK, FILL, FULL, GREY, LAM, STEEL, STILL, WATER, WOOD, figure, graph, math, page, rect, ten, tint, words

ROWS = (("still air", 0.026, WATER), ("mineral wool", 0.04, STILL), ("dry cloth", 0.05, STILL), ("wood", 0.15, WOOD), ("still water", 0.60, WATER),
        ("brick", 0.7, BRICK), ("window glass", 1.0, GREY), ("stainless steel", 16, STEEL), ("aluminium", 235, STEEL), ("copper", 400, BRICK))
assert all(LAM.get({"window glass": "glass"}.get(n, n), v) == v for n, v, _ in ROWS)


@figure("t2-03-ladder-of-conductivity", size=(FULL, 3.2), kind="graph",
        alt="Ten bars on an axis in powers of ten from 0.01 to 1000 watts for each metre and kelvin. Still air is at the bottom with 0.026, "
            "then wool, cloth, wood, water, brick and glass near 1, steel with 16, aluminium with 235 and copper with 400.")
def views(c):
    page(c, FULL, 3.2)
    at = lambda v: 3.6 + 1.72 * (math.log10(v) + 2)                 # noqa: E731
    for k in range(-2, 4):
        x = at(10.0**k)
        c.segment((x, 1.35), (x, 7.8), color=tint(GREY, 0.75), width=0.5, layer=BACK)
        words(c, x, 1.0, ten(k))
    words(c, 7.9, 0.4, "thermal conductivity in W/(m K), in powers of ten")
    for i, (name, v, ink) in enumerate(ROWS):
        y = 1.7 + 0.62 * i
        rect(c, at(0.01), y - 0.2, at(v), y + 0.2, colour=ink, fill=ink, k=0.6, width=0.8)
        words(c, 3.4, y, name, pos="left")
        text = f"{v:g}"
        rect(c, at(v) + 0.1, y - 0.18, at(v) + 0.25 + 0.19 * len(text), y + 0.18, colour=None, fill="#FFFFFF", k=0.0, width=0, layer=FILL)
        words(c, at(v) + 0.12, y, text, pos="right")

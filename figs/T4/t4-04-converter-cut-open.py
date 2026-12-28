"""T4, Chapter 4, Section 6. A converter with three beds and cooling between them. An idea without sizes."""

from _t4_04 import ENERGY, FAR, FAST, FULL, MASS, STEEL, arrow, figure, page, rect, rings, says, tint, words

H = 3.4


@figure("t4-04-converter-cut-open", size=(FULL, H), kind="apparatus",
        alt="A tower cut open. Gas comes in at the top at 400 degrees Celsius and goes down through three beds of iron. Each bed warms the gas, and between two beds the gas gives heat away in a cooler. The temperatures at the ends of the beds are 523, 487 and 460 degrees. The gas leaves below with 18 percent of ammonia.")
def way(c):
    page(c, FULL, H)
    c.rounded_rect(4.2, 0.35, 7.8, 8.15, 0.5, color=STEEL, width=3.0, fill=tint(STEEL, 0.85))
    c.rounded_rect(4.42, 0.55, 7.58, 7.95, 0.4, color=STEEL, width=0.8, fill="#ffffff")
    beds = ((5.65, 7.1, "bed 1", "400 °C", "523 °C"), (3.35, 4.45, "bed 2", "430 °C", "487 °C"), (1.2, 2.2, "bed 3", "410 °C", "460 °C"))
    for y0, y1, name, start, end in beds:
        rect(c, 4.55, y0, 7.45, y1, width=0.9, fill=tint(FAST, 0.85))
        rings(c, 4.55, y0, 7.45, y1, colour="#7A6A5F")
        words(c, 3.9, (y0 + y1) / 2, name, pos="left")
        words(c, 8.1, y1 - 0.05, "in at " + start, pos="right", colour=FAR)
        words(c, 8.1, y0 + 0.05, "out at " + end, pos="right", colour=FAST)
    for y in (5.05, 2.77):
        c.path([(4.75, y + 0.1), (5.2, y - 0.15), (5.65, y + 0.1), (6.1, y - 0.15), (6.55, y + 0.1), (7.0, y - 0.15), (7.3, y + 0.1)], color=FAR, width=1.8)
        arrow(c, [(4.1, y), (2.5, y)], "energy")
        words(c, 2.35, y, "heat out", pos="left", colour=ENERGY)
    arrow(c, [(6.0, 8.6), (6.0, 7.2)], "mass")
    arrow(c, [(6.0, 1.15), (6.0, 0.1)], "mass")
    words(c, 6.25, 8.4, "gas with 3 percent of ammonia", pos="right", colour=MASS)
    words(c, 4.0, 0.2, "out with 18 percent", pos="left", colour=MASS)
    says(c, 13.3, 0.25, "drawn: no scale; numbers of our model")

"""P3, Chapter 3, opening: the label of an invented packet of biscuits. The sum with the factors of the law is in p3-03-label-to-kilojoule."""

from _p3_03 import HEAT, STOCK, page, rect, tint, words

from chb.figlib import FULL, figure

ROWS = (("Fat", 22, 9, 37), ("Carbohydrate", 63, 4, 17), ("Fibre", 3, 2, 8), ("Protein", 6, 4, 17))


@figure("p3-03-opening-label", size=(FULL, 2.75), aspect="auto", kind="drawing",
        alt="A packet of biscuits and the table on its back. In 100 g: energy 2011 kJ or 480 kcal, fat 22 g, carbohydrate 63 g, fibre 3 g, protein 6 g. "
            "The energy stands in a red frame with a question mark.")
def label(c):
    page(c, FULL, 2.75)
    kcal, kj = sum(g * a for _, g, a, _ in ROWS), sum(g * b for _, g, _, b in ROWS)
    assert (kcal, kj) == (480, 2011)
    # the packet from the front
    c.path([(0.3, 0.5), (5.0, 0.35), (5.15, 6.3), (0.45, 6.55)], closed=True, fill="#F0D9A8", color="ink", width=1.1)
    for k in range(12):
        x = 0.45 + 0.39 * k
        c.path([(x, 6.52 - 0.02 * k), (x + 0.2, 6.76 - 0.02 * k), (x + 0.39, 6.5 - 0.02 * k)], color="ink", width=0.8)
    c.path([(0.33, 4.55), (5.09, 4.35), (5.12, 5.55), (0.4, 5.75)], closed=True, fill="#0F6868", color=None)
    c.text((2.74, 5.05), r"\strut Oat Moons", color="white", gap=0, size="Large")
    for x, y in ((1.6, 2.9), (3.6, 2.8), (2.6, 1.5)):
        c.circle((x, y), 0.85, n=60, fill="#C68E4A", color="#7A4E1D", width=1.2)
        for a, b in ((-0.4, 0.2), (0.1, 0.45), (0.35, -0.1), (-0.15, -0.35), (0.0, 0.05)):
            c.circle((x + a, y + b), 0.07, n=16, fill="#7A4E1D", color=None)
    # the table on the back
    x0, x1, top = 6.2, 13.0, 6.5
    rect(c, x0, 0.45, x1, top, "white", width=1.2)
    words(c, x0 + 0.3, top - 0.45, "In 100 g", pos="right")
    c.segment((x0 + 0.2, top - 0.85), (x1 - 0.2, top - 0.85), color="ink", width=1.6)
    rect(c, x0 + 0.15, top - 2.35, x1 - 0.15, top - 1.0, tint(HEAT, 0.9), HEAT, 1.8)
    words(c, x0 + 0.3, top - 1.67, "Energy", pos="right")
    words(c, x1 - 0.75, top - 1.4, f"{kj} kJ", pos="left")
    words(c, x1 - 0.75, top - 1.95, f"{kcal} kcal", pos="left")
    c.text((x1 - 0.42, top - 1.67), r"\strut ?", color=HEAT, gap=0, size="Large")
    for k, (name, g, _, _) in enumerate(ROWS):
        y = top - 2.85 - 0.72 * k
        words(c, x0 + 0.3, y, name, pos="right")
        words(c, x1 - 0.75, y, f"{g} g", pos="left")
        c.segment((x0 + 0.2, y - 0.36), (x1 - 0.2, y - 0.36), color=tint(STOCK, 0.6), width=0.6)

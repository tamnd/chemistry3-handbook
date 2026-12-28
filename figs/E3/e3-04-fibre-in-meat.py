"""E3, Chapter 4, fig:egg-fibre. From the steak to the two proteins of a muscle thread, in four steps down."""

from _e3_04 import FULL, GREY, INK, PALE, PLATE, PROTEIN, WATER, figure, lines, math, page, spline, tint, way, words

ACTIN = "#0F6868"


@figure("e3-04-fibre-in-meat", size=(FULL, 3.0), aspect="auto", kind="drawing",
        alt="Four pictures, each a part of the one before. A steak with bundles of fibres. A bundle, seen from the end, with round "
            "fibres in a grey skin of collagen. One fibre 0.1 millimetres thick, full of threads of 1 micrometre. One thread "
            "with thick red rods of myosin and thin green rods of actin side by side and blue water between them.")
def fibre(c):
    page(c, FULL, 3.0)
    c.path(spline([(0.3, 3.0), (0.25, 4.6), (0.9, 5.4), (2.0, 5.3), (2.75, 4.6), (2.7, 3.2), (1.9, 2.5), (0.9, 2.45), (0.3, 3.0)]), closed=True, color=INK, fill=tint(PROTEIN, 0.6), width=1.4, layer=PLATE)
    for x, y in ((0.8, 3.2), (1.4, 3.1), (2.05, 3.25), (0.7, 3.9), (1.35, 3.8), (2.0, 3.95), (0.85, 4.6), (1.5, 4.55), (2.15, 4.55)):
        c.circle((x, y), 0.27, color=PROTEIN, fill=tint(PROTEIN, 0.75), width=0.7)
    c.circle((4.75, 3.9), 1.35, color=GREY, fill="#E5E7EB", width=2.6, layer=PLATE)
    spots = [(0, 0)] + [(0.52 * math.cos(math.radians(60 * k)), 0.52 * math.sin(math.radians(60 * k))) for k in range(6)] + [(1.0 * math.cos(math.radians(30 * k + 15)), 1.0 * math.sin(math.radians(30 * k + 15))) for k in range(12)]
    for u, v in spots:
        c.circle((4.75 + u, 3.9 + v), 0.235, color=PROTEIN, fill=tint(PROTEIN, 0.7), width=0.8)
    c.polygon([(7.0, 2.6), (9.4, 2.6), (9.4, 5.2), (7.0, 5.2)], color=PROTEIN, fill=tint(PROTEIN, 0.85), width=1.4, layer=PLATE)
    for k in range(9):
        c.segment((7.0, 2.89 + 0.255 * k), (9.4, 2.89 + 0.255 * k), color=PROTEIN, width=0.8)
    c.polygon([(10.3, 2.6), (13.2, 2.6), (13.2, 5.2), (10.3, 5.2)], color=PROTEIN, fill=PALE, width=1.4, layer=PLATE)
    for k in range(4):
        y = 2.95 + 0.64 * k
        for a, b in ((10.3, 11.3), (12.2, 13.2)):
            c.segment((a, y), (b, y), color=ACTIN, width=1.3)
        if k < 3:
            c.segment((10.85, y + 0.32), (12.65, y + 0.32), color=PROTEIN, width=3.6)
    for a, b in ((2.85, 3.35), (6.2, 6.9), (9.5, 10.2)):
        way(c, (a, 3.9), (b, 3.9))
    for x, one in ((1.5, ("steak",)), (4.75, ("bundle of", "fibres")), (8.2, ("one fibre,", "0.1 mm thick,", "2 to 3 cm long")), (11.75, ("one thread,", "1 µm thick"))):
        lines(c, x, 1.95, one, pos="center")
    words(c, 4.75, 5.75, "around it: collagen", color="mutedtext")
    words(c, 10.35, 6.35, "myosin", pos="right", color=PROTEIN)
    words(c, 13.2, 6.35, "actin", pos="left", color=ACTIN)
    c.segment((11.0, 6.05), (11.3, 4.62), color=PROTEIN, width=0.8)
    c.segment((12.75, 6.05), (12.75, 4.9), color=ACTIN, width=0.8)
    words(c, 11.75, 0.75, "water between them", color=WATER)

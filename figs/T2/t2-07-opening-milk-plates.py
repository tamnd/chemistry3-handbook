"""T2, Chapter 7, fig:hxr-opening-milk-plates. A stack of plates in a dairy, cut open, with the way of the milk."""

from _t2_07 import BACK, COLD, FULL, HEAT, STEEL, arrow, figure, page, rect, says, words


@figure("t2-07-opening-milk-plates", size=(FULL, 3.6), kind="apparatus",
        alt="Eight upright steel plates with seven gaps between them. Hot milk runs down in four gaps and cold milk runs up in the three gaps between. "
            "Hot milk comes in at the top with 74 degrees and leaves at the bottom with 11. Cold milk comes in at the bottom with 4 degrees and leaves at the top with 67.")
def views(c):
    page(c, FULL, 3.6)
    x0, w, y0, y1 = 3.6, 0.92, 1.9, 7.3
    n = 12
    for i in range(7):
        hot = i % 2 == 0
        a = x0 + i * w
        for k in range(n):
            t = (k + 0.5) / n
            ink, share = (HEAT, 0.92 - 0.55 * t) if hot else (COLD, 0.45 + 0.47 * t)
            rect(c, a, y0 + (y1 - y0) * k / n, a + w, y0 + (y1 - y0) * (k + 1) / n, colour=None, fill=ink, k=share, width=0, layer=BACK)
        for u in (0.28, 0.62):
            m = y0 + u * (y1 - y0)
            p, q = (a + w / 2, m + 0.45), (a + w / 2, m - 0.45)
            arrow(c, *((p, q) if hot else (q, p)), HEAT if hot else COLD, 2.0)
    for i in range(8):
        a = x0 + i * w
        rect(c, a - 0.07, y0 - 0.25, a + 0.07, y1 + 0.25, colour=STEEL, fill=STEEL, k=0.2, width=0.6)
    top, low = y1 + 0.85, y0 - 0.85
    c.path([(x0 - 0.6, top), (x0 + 6.5 * w, top)], color=HEAT, width=3.0)
    c.path([(x0 + 0.5 * w, low), (x0 + 7.6 * w, low)], color=HEAT, width=3.0)
    for i in (0, 2, 4, 6):
        a = x0 + (i + 0.5) * w
        arrow(c, (a, top), (a, y1 + 0.1), HEAT, 2.0)
        arrow(c, (a, y0 - 0.1), (a, low), HEAT, 2.0)
    for i in (1, 3, 5):
        a = x0 + (i + 0.5) * w
        c.path([(a, y1), (a, y1 + 0.42)], color=COLD, width=2.0)
        c.path([(a, y0 - 0.42), (a, y0)], color=COLD, width=2.0)
    c.path([(x0 + 1.5 * w, y1 + 0.42), (x0 + 7.6 * w, y1 + 0.42)], color=COLD, width=3.0)
    c.path([(x0 - 0.6, y0 - 0.42), (x0 + 5.5 * w, y0 - 0.42)], color=COLD, width=3.0)
    words(c, 2.8, top - 0.1, ["hot milk in", "74 °C"], pos="left", colour=HEAT)
    words(c, 2.8, y0 - 0.45, ["cold milk in", "4 °C"], pos="left", colour=COLD)
    words(c, 10.75, y1 + 0.3, ["warm milk out", "67 °C"], pos="right", colour=COLD)
    words(c, 10.75, low + 0.05, ["cooled milk out", "11 °C"], pos="right", colour=HEAT)
    words(c, 10.5, 4.9, ["thin plates of steel,", "a narrow gap", "between them"], pos="right", colour="mutedtext")
    words(c, 2.8, 4.7, ["hot down,", "cold up,", "in every", "second gap"], pos="left", colour="mutedtext")
    says(c, 13.2, 0.2, "computed for 90 \\% of the heat back")

"""T3, Chapter 8, fig:dgr-check-which-jar. The balance of 100 carbon atoms for three invented substances after 28 days."""

from _t3 import GONE, GREY, MARK, ROUND, STRUT, WRONG, page, says, words
from _t3_03 import bar
from _t3_08 import MUD, water

from chb.figlib import FULL, figure


@figure("t3-08-check-which-jar", size=(FULL, 3.0), kind="graph",
        alt="Three long bars of 100 carbon atoms. A has 60 in gas, 30 in cells, 2 stuck and 8 in the water. B has 8 in gas, 4 in "
            "cells, 85 stuck and 3 in the water. C has 15 in gas, 7 in cells, 3 stuck, 70 pieces in the water and 5 unchanged in "
            "the water.")
def views(c):
    page(c, FULL, 3.0)
    W, X = 9.6, 2.0
    KEYS = (("gas", GONE), ("cells", MUD), ("stuck", GREY), ("pieces in the water", ROUND), ("whole in the water", WRONG))
    for y, name, parts in ((5.2, "A", (60, 30, 2, 0, 8)), (3.7, "B", (8, 4, 85, 0, 3)), (2.2, "C", (15, 7, 3, 70, 5))):
        assert sum(parts) == 100
        words(c, 1.4, y + 0.4, name)
        x = X
        for k, (n, (key, ink)) in enumerate(zip(parts, KEYS, strict=True)):
            w = W * n / 100
            bar(c, x, y, w, 0.8, ink, hatch=k in (2, 4))
            if n >= 15:
                c.rounded_rect(x + w / 2 - 0.3, y + 0.2, x + w / 2 + 0.3, y + 0.6, 0.1, color=None, fill="white", layer=MARK)
                c.text((x + w / 2, y + 0.4), STRUT + f"{n}", pos="center", size="small", gap=0)
            x += w
        rest = parts[3] + parts[4]
        words(c, X + W + 0.2, y + 0.4, f"water: {rest}", pos="right")
    x = 0.5
    for k, (key, ink) in enumerate(KEYS):
        bar(c, x, 6.75, 0.35, 0.35, ink, hatch=k in (2, 4))
        words(c, x + 0.45, 6.92, key, pos="right")
        x += 0.95 + 0.155 * len(key) + 0.35
    words(c, X, 1.55, "100 carbon atoms of each substance, after 28 days", pos="right", colour="mutedtext")
    says(c, 13.1, 0.5, "invented substances")

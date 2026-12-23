"""E1, Chapter 1, fig:soa-hardness-scale. The classes of hardness of the Drinking Water Inspectorate, from data/E1/hardness-classes."""

from _e1 import METAL, page
from _e1_01 import STRUT, rows, tint

from chb.figlib import FILL, FULL, figure

LAST = 370


@figure("e1-01-hardness-scale", size=(FULL, 1.4), kind="graph",
        alt="A bar from 0 to more than 300 milligrams of calcium carbonate in a litre, cut into five classes: soft up to 100, slightly hard to 150, "
            "moderately hard to 200, hard to 300, and very hard above 300. The colour gets darker with the hardness.")
def hardness_scale(c):
    page(c, FULL, 1.4)
    data = rows("data/E1/hardness-classes/extract/classes.csv")
    assert [r["class"] for r in data] == ["soft", "slightly hard", "moderately hard", "hard", "very hard"]

    def at(v):
        return 0.35 + 12.6 * v / LAST

    for k, r in enumerate(data):
        a, b = at(float(r["from_mg_per_L"])), at(float(r["to_mg_per_L"] or LAST))
        last = not r["to_mg_per_L"]
        c.path([(a, 1.15), (b, 1.15)] + ([(b + 0.35, 1.7)] if last else []) + [(b, 2.25), (a, 2.25)], closed=True, color=METAL, width=0.8,
               fill=tint(METAL, 0.93 - 0.14 * k), layer=FILL)
        words = r["class"].split(" ") if k in (1, 2) else [r["class"]]
        for j, t in enumerate(words):
            c.text(((a + b) / 2, 1.7 + 0.21 * (len(words) - 1) - 0.42 * j), STRUT + t)
        c.text((a, 0.85), STRUT + r["from_mg_per_L"])
    c.text((6.65, 0.35), STRUT + "calcium carbonate, mg in a litre of water")
    c.text((0.35, 2.85), STRUT + "more foam", pos="right", gap=0, color="mutedtext")
    c.text((12.95, 2.85), STRUT + "more scum", pos="left", gap=0, color="mutedtext")
    c.arrow((2.8, 2.85), (10.5, 2.85), color="muted", width=0.9)

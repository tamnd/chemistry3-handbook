"""T1, Chapter 12, Section 1. What a kilogram cost in the United States in 2024, on powers of ten. Estimates of the Mineral Commodity
Summaries 2025 of the U.S. Geological Survey, each with its own entry in refs/, turned into dollars for a kilogram by us."""

from _t1 import page
from _t1_12 import GREY, MASS, dot, log, words

from chb.figlib import FULL, figure

H = 2.85
# name, dollars for a kilogram, how high its flag stands over the ruler (or below it), and whether the words stand to the right of the pole
GOODS = [(["crushed", "stone"], 0.0175, 0.75, False), ("sulfur", 0.050, -0.95, False), ("rock salt", 0.056, 1.8, False), ("cement", 0.16, -2.55, True),
         ("quicklime", 0.19, -1.85, True), ("soda ash", 0.22, -1.15, True), ("vacuum salt", 0.23, 2.5, True), ("ammonia", 0.485, 0.75, False),
         ("aluminium", 2.87, 1.3, False), ("copper", 9.48, -1.05, False), ("nickel", 17.0, 1.6, False), ("silver", 891, 0.75, False),
         ("platinum", 30543, -1.05, False), ("gold", 77162, 0.75, False)]
assert GOODS == sorted(GOODS, key=lambda g: g[1]) and round(440 / 907.18474, 3) == 0.485


def money(v):
    return f"{v:g}" if v < 1000 else f"{v:,.0f}"


@figure("t1-12-ruler-of-prices", size=(FULL, H), kind="graph",
        alt="A ruler with powers of ten from one cent to a hundred thousand dollars for a kilogram. From left to right: crushed stone 0.0175, sulfur 0.05, rock salt 0.056, cement 0.16, quicklime 0.19, soda ash 0.22, vacuum salt 0.23, ammonia 0.485, aluminium 2.87, copper 9.48, nickel 17, silver 891, platinum 30,543 and gold 77,162.")
def way(c):
    page(c, FULL, H)
    x0, x1, y = 0.7, 12.7, 3.25

    def at(v):
        return x0 + (x1 - x0) * (log(v) + 2) / 7

    c.segment((x0, y), (x1, y), width=1.2)
    for k in range(-2, 6):
        x = at(10**k)
        c.segment((x, y - 0.13), (x, y + 0.13), width=1.0)
    for k, name in ((-2, "0.01"), (0, "1"), (1, "10"), (2, "100"), (3, "1000"), (4, "10,000")):
        words(c, at(10**k) + (0.0 if k != 1 else 0.12), y - 0.38, name, colour="mutedtext", halo=True)
    for name, v, h, flag in GOODS:
        x = at(v)
        strong = name == "ammonia"
        colour = MASS if strong else "ink"
        c.segment((x, y), (x, y + h), color=GREY, width=0.7)
        dot(c, (x, y), MASS if strong else GREY, 0.12 if strong else 0.08)
        if flag:
            c.segment((x, y + h), (x + 0.15, y + h), color=GREY, width=0.7)
            words(c, x + 0.17, y + h, f"{name} {money(v)}", pos="right", gap=2, colour=colour, halo=True)
        else:
            rows = [*([name] if isinstance(name, str) else name), money(v)]
            words(c, max(x, 1.0) + (0.17 if strong else 0), y + h + (0.1 + 0.18 * len(rows)) * (1 if h > 0 else -1), rows, colour=colour, line=0.36)
    words(c, x0 - 0.1, 6.75, "dollars for one kilogram, 2024", pos="right", colour="mutedtext")

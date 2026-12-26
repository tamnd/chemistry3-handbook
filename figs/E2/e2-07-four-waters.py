"""E2, Chapter 7: seven ions in rain, in two rivers and in the sea, on a scale of powers of ten."""

from _e2_07 import AMAZON, BACK, FINE, FULL, INK, MISSISSIPPI, SEA, TEX, Plot, figure, math, page, rows, words

H = 3.1
from_grid = {r["ion"]: float(r["mg_l"]) for r in rows("E2/nadp-rain/extract/ions.csv") if r["year"] == "2024"}
RAIN = {i: from_grid[i] for i in ("Ca", "Mg", "Na", "K", "SO4", "Cl")}
ORDER = ("Ca", "Mg", "Na", "K", "HCO3", "SO4", "Cl")
WATERS = (("R", "rain", RAIN, "#BAE6FD"), ("A", "Amazon", AMAZON, "#7DD3FC"), ("M", "Mississippi", MISSISSIPPI, "#0EA5E9"), ("S", "sea", SEA, "#075985"))


@figure("e2-07-four-waters", size=(FULL, H), kind="graph",
        alt="Seven groups of up to four bars, one group for each ion, on a scale from 0.01 to 100,000 milligrams in a litre. The bars stand for rain, Amazon, Mississippi and sea, marked R, A, M and S. In nearly each group the bars grow by large steps from left to right. In hydrogencarbonate the sea is no higher than the Mississippi, and the rain has no bar. The Amazon has no bar for potassium.")
def draw(c):
    page(c, FULL, H)
    p = Plot(c, (1.55, 1.0, 13.3, 6.75), (0, 7), (-2, 5))
    for k in range(-2, 6):
        y = p.at(0, k)[1]
        c.segment((1.55, y), (13.3, y), color="light", width=0.6, layer=BACK)
        words(c, 1.4, y, f"{10**k:,}" if k > 3 else (str(10**k) if k >= 0 else f"{10.0**k:g}"), pos="left", size=FINE)
    c.segment((1.55, 1.0), (1.55, 6.75), width=0.8)
    c.segment((1.55, 1.0), (13.3, 1.0), width=0.8)
    for g, ion in enumerate(ORDER):
        words(c, p.at(g + 0.5, 0)[0], 0.6, TEX[ion])
        for k, (letter, _, water, color) in enumerate(WATERS):
            x0, x1 = p.at(g + 0.09 + 0.205 * k, 0)[0], p.at(g + 0.09 + 0.205 * (k + 1), 0)[0]
            if ion in water:
                top = p.at(0, math.log10(water[ion]))[1]
                c.polygon([(x0, 1.0), (x1, 1.0), (x1, top), (x0, top)], fill=color, color=INK, width=0.6)
                words(c, (x0 + x1) / 2, top + 0.2, letter, size=FINE)
    words(c, 0.1, 7.45, "milligrams in a litre", pos="right")
    x = 4.6
    for letter, name, _, color in WATERS:
        c.polygon([(x, 7.3), (x + 0.3, 7.3), (x + 0.3, 7.6), (x, 7.6)], fill=color, color=INK, width=0.6)
        words(c, x + 0.42, 7.45, f"{letter} {name}", pos="right")
        x += 1.35 + 0.17 * len(name)
    words(c, 7.4, 0.12, "Each line up is a factor of ten.", "muted", size=FINE)

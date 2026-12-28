"""P8, Chapter 9: three maps without names, with only four kinds of land."""

from _p8_09 import FULL, LAND, figure, icon, lands, page, plot, rect, says, words

FOUR_KINDS = {"liquid": "liquid", "rods": "rods", "sheets": "sheets", "between": "mixed", "mixed": "mixed", "crystals": "mixed"}
PLACES = {"CTAB": (("liquid", 13, 65), ("rods", 48, 65), ("sheets", 87.5, 91)), "DDAB": (("sheets", 50, 60),), "SDS": (("liquid", 19, 60), ("rods", 52, 65), ("sheets", 80, 88))}


@figure("p8-09-problem-whose-map", size=(FULL, 2.65), kind="graph",
        alt="Three maps with the share of soap to the right and the temperature upwards. Map 1 has a wide land of rods from about 25 percent on, with a "
            "clear liquid before it from about 24 °C up and sheets behind it. Map 2 has no rods, and sheets begin at the left edge. Map 3 has a clear liquid "
            "up to 39 percent, then rods from 42 percent on, and sheets behind them in the warm part.")
def whose(c):
    page(c, FULL, 2.65)
    for k, (name, icons) in enumerate(PLACES.items()):
        x0 = 0.95 + 4.4 * k
        box = (x0, 2.05, x0 + 3.45, 5.7)
        at = plot(c, box, (0, 100), (0, 100), (0, 50, 100), (0, 20, 50, 100) if k == 1 else (0, 50, 100), "soap, \\% by mass", "")
        lands(c, at, name, 20 if name == "DDAB" else 0, 100, join=FOUR_KINDS)
        rect(c, *at(0, 20 if k == 1 else 0), *at(100, 100), "ink", 0.8)
        for what, w, t in icons:
            icon(c, what, *at(w, t), 0.5 if w == 87.5 else 0.62, frame=False)
        words(c, x0 + 1.72, 6.35, f"Map {k + 1}")
    words(c, 0.15, 6.35, "°C", pos="right", gap=0, colour="mutedtext")
    for x, what, t in ((0.4, "liquid", "clear liquid"), (3.65, "rods", "rods"), (5.75, "sheets", "sheets"), (8.1, "mixed", "all others")):
        rect(c, x - 0.25, 0.3, x + 0.25, 0.8, "ink", 0.7, LAND[what])
        if what != "mixed":
            icon(c, what, x, 0.55, 0.46, frame=False)
        words(c, x + 0.35, 0.55, t, pos="right", gap=0)
    says(c, 13.3, 0.55, "measured borders")

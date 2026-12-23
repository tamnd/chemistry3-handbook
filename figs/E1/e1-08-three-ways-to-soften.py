"""E1, Chapter 8, fig:lau-three-bars. Grams of three builders for 10 L of water with 250 mg/L, and the soap lost with none."""

from _e1 import page, tint
from _e1_08 import STRUT

from chb.figlib import FULL, figure

MOL = 10 * 0.250 / 100.1                 # calcium ions in 10 L, counted as calcium carbonate
ROWS = (("washing soda", 106.0 * MOL, "makes a solid", "#1D4ED8"), ("zeolite A", 2191 / 6 * MOL, "exchanges the ions", "#1D4ED8"),
        ("sodium citrate", 294.1 * MOL, "holds the ion", "#1D4ED8"), ("no builder: soap lost", 2 * 306.5 * MOL, "grey flakes on the cloth", "#6B7280"))
assert [round(g, 2) for _, g, _, _ in ROWS] == [2.65, 9.12, 7.35, 15.31]
SHOWN = ("2.65 g", "9.1 g", "7.35 g", "15 g")


@figure("e1-08-three-ways-to-soften", size=(FULL, 1.75), kind="graph",
        alt="Four bars for ten litres of water: 2.65 grams of washing soda, 9.1 grams of zeolite A, 7.35 grams of sodium citrate, and 15 grams of soap "
            "that are lost when no builder is there.")
def ways(c):
    page(c, FULL, 1.75)
    x0, k = 3.95, 0.4
    for i, ((name, g, how, colour), t) in enumerate(zip(ROWS, SHOWN, strict=True)):
        y = 3.9 - 0.98 * i
        c.text((x0 - 0.15, y), STRUT + name, pos="left", gap=0)
        c.path([(x0, y - 0.24), (x0 + k * g, y - 0.24), (x0 + k * g, y + 0.24), (x0, y + 0.24)], closed=True, color=colour, width=0.9, fill=tint(colour, 0.65))
        end = x0 + k * g + 0.12
        c.text((end, y), STRUT + t, pos="right", gap=0)
        c.text((end + 1.15, y) if i < 3 else (x0 + 0.15, y), STRUT + how, pos="right", gap=0, color="mutedtext" if i < 3 else "ink")
    c.segment((x0, 0.45), (x0, 4.35), width=0.8)

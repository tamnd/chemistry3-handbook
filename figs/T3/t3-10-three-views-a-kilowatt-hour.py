"""T3, Chapter 10, fig:lca-three-views. One turn of the dryer: what one sees, what the particles do, what the account says."""

import math

from _t3 import ENERGY, GREY, MASS, WATER, arrow, page, says, tint, words
from _t3_10 import CLOTH, DRY, GRID, drum

from chb.figlib import figure


@figure("t3-10-three-views-a-kilowatt-hour", size=(5.3, 3.4), kind="three-views",
        alt="Three boxes. You see: a dryer with a shirt behind the window, and warm damp air that leaves. The particles: water molecules sit between the fibres of the cloth, some of them have left it. The account: 0.15 kilograms of cloth times 0.5 kilowatt hours for a kilogram times 0.177 kilograms for a kilowatt hour gives 0.013 kilograms of carbon dioxide equivalent.")
def fig(c):
    page(c, 5.3, 3.4)
    for x0, x1, t in ((0.2, 4.0, "you see"), (4.25, 8.35, "the particles"), (8.6, 13.25, "the account")):
        c.rounded_rect(x0, 1.0, x1, 8.4, 0.15, color=GREY, width=0.8)
        words(c, (x0 + x1) / 2, 8.02, t)
    drum(c, 2.1, 5.2, 1.45, waves=True)
    arrow(c, [(2.1, 3.65), (2.1, 2.5)], "energy")
    words(c, 2.1, 1.85, ["warm, damp air", "0.075 kWh"])
    for k, x in enumerate((4.75, 5.35, 5.95)):
        c.path([(x + 0.12 * math.sin(1.6 * t + k), 2.4 + t) for t in [i * 0.25 for i in range(20)]], color=MASS, width=5)
    words(c, 5.4, 1.85, "fibres")
    for x, y, a in ((5.05, 3.0, 0), (5.1, 4.2, 40), (5.05, 5.6, 80), (5.65, 3.5, 160), (5.7, 4.9, 20), (5.62, 6.3, 120), (6.9, 3.4, 30), (7.6, 4.4, 100), (6.8, 5.3, 200), (7.7, 6.0, 300), (7.1, 6.8, 60)):
        for s in (-52, 52):
            b = math.radians(a + s)
            c.circle((x + 0.13 * math.cos(b), y + 0.13 * math.sin(b)), 0.075, fill="white", color=WATER, width=0.8)
        c.circle((x, y), 0.12, fill=tint(WATER, 0.4), color=WATER, width=0.8)
    c.arrow((6.35, 4.1), (6.95, 4.35), color=ENERGY, width=1.0)
    words(c, 7.35, 1.85, "water")
    for k, (a, b) in enumerate((("cloth", f"{CLOTH:.2f} kg"), ("times", f"{DRY:.1f} kWh/kg"), ("times", f"{GRID['United Kingdom']:.3f} kg/kWh"))):
        words(c, 8.8, 6.9 - 0.7 * k, a, pos="right", colour="mutedtext")
        words(c, 13.05, 6.9 - 0.7 * k, b, pos="left")
    c.segment((8.9, 5.05), (12.95, 5.05), width=0.9)
    words(c, 13.05, 4.6, f"{CLOTH * DRY * GRID['United Kingdom']:.3f} kg", pos="left")
    words(c, 10.92, 3.6, ["carbon dioxide", "and gases like it"])
    words(c, 10.92, 1.85, ["not seen,", "not weighed"], colour="mutedtext")
    says(c, 13.2, 0.45, "computed with our numbers and a factor of 2025")

"""P2, Chapter 10, fig:sto-cave-map. One drop from the rain through the soil and the rock into the cave."""

import math

from _p2_10 import AIR, CLEAR, K1, KH, MARK, SOIL, STONE, STONE_LINE, tint

from chb.figlib import BACK, FULL, figure

WATER = "#7FA9C9"
RAIN, WET = (-math.log10(math.sqrt(K1 * KH * p)) for p in (4.2e-4, 0.010))
assert (round(RAIN, 1), round(WET, 1)) == (5.6, 4.9)
HELD = [round(w["ca"] * 100090) for w in (SOIL, AIR)]
assert HELD == [139, 49] and HELD[0] - HELD[1] == 90
STOPS = ((10.6, "rain", "0.0004", RAIN, 0), (8.2, "in the soil", "0.010", WET, 0), (5.0, "at the rock", "0.010", SOIL["ph"], HELD[0]),
         (1.7, "in the cave", "0.0004", AIR["ph"], HELD[1]))


@figure("p2-10-cave-map", size=(FULL, 3.2), kind="drawing",
        alt="Left a cut through a hill with rain, soil, limestone and a cave with a stalactite. A line goes from each of "
            "four places to a row of a table. Rain: carbon dioxide 0.0004 bar, pH 5.6, no limestone. In the soil: 0.010 "
            "bar, pH 4.9, none. At the rock: 0.010 bar, pH 7.3, 139 mg. In the cave: 0.0004 bar, pH 8.2, 49 mg.")
def cave_map(c):
    w = 8.4
    c.path([(0, 0), (w, 0), (w, 7.2), (0, 7.2)], closed=True, color=None, fill=tint(STONE, 0.15), layer=BACK)
    c.path([(0, 7.2), (w, 7.2), (w, 9.0), (0, 9.0)], closed=True, color=None, fill="#8A6A4A", layer=BACK)
    c.segment((0, 9.0), (w, 9.0), color="#4F7F3A", width=2.4)
    c.path([(1.2, 0.5), (1.0, 2.0), (2.0, 3.3), (4.4, 3.7), (6.8, 3.3), (7.6, 2.0), (7.4, 0.5)], closed=True, color=STONE_LINE,
           width=0.9, fill="#F7F4EE")
    c.path([(2.2, 0.5), (6.4, 0.5), (6.1, 0.8), (2.6, 0.8)], closed=True, color=None, fill=CLEAR)
    c.path([(4.1, 3.72), (4.35, 2.2), (4.5, 2.2), (4.75, 3.72)], closed=True, color=STONE_LINE, width=0.8, fill=STONE)
    c.path([(4.6, 9.0), (4.2, 7.2), (4.55, 6.0), (4.2, 5.0), (4.43, 3.7)], color=WATER, width=2.0)
    drops = [(4.43, 10.6), (4.4, 8.2), (4.3, 5.0), (4.43, 1.7)]
    for x in (1.0, 2.6, 6.2, 7.7):
        c.segment((x, 11.0), (x - 0.2, 10.2), color=WATER, width=1.0)
    for (x, y), (_, name, gas, ph, held) in zip(drops, STOPS, strict=True):
        c.circle((x, y), 0.26, color="ink", width=0.7, fill=WATER)
        c.segment((x + 0.4, y), (9.6, y), color="muted", width=0.7)
        c.text((10.0, y), name, pos="right", gap=0)
        c.text((17.2, y), gas, pos="left", gap=0)
        c.text((20.0, y), f"{ph:.1f}", pos="left", gap=0)
        c.text((23.8, y), f"{held}", pos="left", gap=0, color=MARK if held else "ink")
    c.text((16.2, 12.9), "carbon dioxide")
    c.text((16.2, 12.1), "in bar")
    c.text((19.6, 12.1), "pH")
    c.text((23.2, 12.9), "limestone")
    c.text((23.2, 12.1), "in mg for a litre")
    for y in (9.4, 6.6, 3.35):
        c.arrow((11.2, y + 0.45), (11.2, y - 0.45), color="muted", width=0.8)
    c.text((11.7, 9.4), "takes up gas", pos="right", gap=0, color="muted")
    c.text((11.7, 6.6), "takes up limestone", pos="right", gap=0, color="muted")
    c.text((11.7, 3.35), "loses gas, and leaves 90 mg of stone", pos="right", gap=0, color="muted")

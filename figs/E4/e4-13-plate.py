"""E4, Chapter 13, Section 13.2: the load of a plate, three ends for a shell, the pressure of carbon dioxide over limestone and silica, water in the plate, and the check on three plates."""

import math

# names
from _e4_lng import (AIR, BACK, BIO, BLUE, CALC, CLAY, COAL, FILL, FULL, GREY, LINE, MAIN, MARK, MELT, METAL, OLIV, RIGHT, SAND, TURN, W, WRONG, arrow, atom, card, drop, figure, free, grid,
                     mark, page, panel, powers, pressure, rect, says, shell, soft, tint, volcano, words)
# end

LOAD = {"mud and shells": (13, 23), "crust of basalt": (22, 29), "top of the mantle": (4, 15)}      # million tonnes of carbon a year, Kelemen and Manning 2015
TOTAL = (40, 66)
assert abs(sum(a for a, _ in LOAD.values()) - TOTAL[0]) <= 1 and abs(sum(b for _, b in LOAD.values()) - TOTAL[1]) <= 1


@figure("e4-13-slab-cut-open", size=(FULL, 2.7), aspect="auto", kind="drawing",
        alt="A column through a plate that goes down. On top half a kilometre of mud and shells, then six kilometres of basalt and gabbro, then mantle rock. Beside each layer a bar shows its carbon in million tonnes a year: 13 to 23, 22 to 29, and 4 to 15.")
def slab(c):
    page(c, FULL, 2.7)
    x0, x1 = 2.2, 4.9
    layers = [(5.35, 5.8, CALC, "0.5 km", "mud and shells"), (2.55, 5.35, METAL, "6 km", "crust of basalt"), (0.9, 2.55, OLIV, "wet part", "top of the mantle")]
    for y0, y1, colour, thick, name in layers:
        rect(c, x0, y0, x1, y1, colour=LINE, width=1.0, fill=tint(colour, 0.5), layer=FILL)
        words(c, x0 - 0.15, (y0 + y1) / 2, thick, pos="left")
        words(c, x1 + 0.2, (y0 + y1) / 2, name, pos="right")
    for x, y in ((2.6, 5.58), (3.1, 5.55), (3.6, 5.6), (4.1, 5.56), (4.55, 5.6), (2.5, 4.9), (3.0, 4.4), (3.5, 5.0), (3.9, 4.5), (4.4, 4.95), (2.8, 3.7), (4.2, 3.6), (4.6, 4.2), (3.4, 3.1), (3.0, 2.1),
                 (4.3, 1.7)):
        atom(c, x, y, 0.07)
    b0, b1 = 8.6, W - 0.5

    def px(v):
        return b0 + (b1 - b0) * v / 30

    for v in (0, 10, 20, 30):
        c.segment((px(v), 0.9), (px(v), 6.1), color="light", width=0.8, layer=BACK)
        words(c, px(v), 6.35, str(v))
    for (y0, y1, colour, _, name) in layers:
        a, b = LOAD[name]
        y = (y0 + y1) / 2
        rect(c, px(a), y - 0.2, px(b), y + 0.2, colour=colour, width=1.2, fill=tint(colour, 0.35), layer=MAIN)
        words(c, (px(a) + px(b)) / 2, y - 0.42, f"{a} to {b}")
    words(c, (x0 + x1) / 2, 6.35, "sea water above", colour=BLUE)
    words(c, W - 0.3, 0.4, r"million tonnes of carbon a year, all plates together", pos="left", colour="mutedtext")
    says(c, 0.2, 0.4, "computed by Kelemen and Manning", pos="right")


@figure("e4-13-three-fates", size=(FULL, 3.0), aspect="auto", kind="drawing",
        alt="A plate with a green layer of limestone goes down below a continent. 1: some mud and shells are scraped off at the edge. 2: carbon leaves the plate with hot water or melt, and a part of it reaches a volcano, another part gets stuck in the plate above. 3: the rest goes on down into the mantle.")
def fates(c):
    page(c, FULL, 3.0)
    top = 5.3
    c.path([(0.2, 0.7), (0.2, 3.6), (4.4, 3.6), (5.6, 3.2), (9.2, 0.7)], closed=True, color=None, width=0, fill=tint(MELT, 0.85), layer=BACK)
    c.path([(8.0, 2.1), (W - 0.2, 2.6), (W - 0.2, 0.7), (10.2, 0.7)], closed=True, color=None, width=0, fill=tint(MELT, 0.85), layer=BACK)
    rect(c, 0.2, 4.4, 5.6, 5.0, colour=None, width=0, fill=tint(BLUE, 0.7), layer=BACK)
    c.path([(5.0, 4.32), (5.6, 5.05), (6.2, top), (W - 0.2, top), (W - 0.2, 2.6), (8.05, 2.1)], closed=True, color=LINE, width=1.0, fill=tint(CLAY, 0.65), layer=FILL)
    c.path([(0.2, 3.6), (4.4, 3.6), (5.6, 3.2), (9.2, 0.7), (10.3, 0.7), (5.9, 3.85), (4.6, 4.2), (0.2, 4.2)], closed=True, color=LINE, width=1.0, fill=tint(METAL, 0.55), layer=MAIN)
    c.path([(0.2, 4.2), (4.6, 4.2), (5.9, 3.85), (10.3, 0.7), (10.65, 0.7), (6.0, 4.05), (4.7, 4.42), (0.2, 4.42)], closed=True, color=CALC, width=0.9, fill=tint(CALC, 0.45), layer=MAIN)
    for k, (x, y) in enumerate(((5.0, 4.62), (5.3, 4.72), (5.55, 4.85))):
        c.path(soft([(x - 0.3, y - 0.2), (x + 0.1, y + 0.18), (x + 0.35, y - 0.1)], closed=True), closed=True, color=CALC, width=0.9, fill=tint(CALC, 0.45), layer=MARK)
    volcano(c, 10.2, top, 1.8, 1.0)
    c.path(soft([(9.3, 1.75), (9.7, 2.6), (10.1, 3.3), (10.2, top)]), color=MELT, width=2.2, layer=MARK, arrow="->")
    for x, y in ((11.0, 3.4), (11.5, 3.1), (11.25, 3.75)):
        c.path(soft([(x - 0.2, y - 0.1), (x, y + 0.14), (x + 0.2, y - 0.06)], closed=True), closed=True, color=CALC, width=0.8, fill=tint(CALC, 0.4), layer=MARK)
    c.path([(10.05, 2.75), (10.8, 3.25)], arrow="->", color=MELT, width=1.6, layer=MARK)
    c.path([(9.75, 1.0), (10.15, 0.72)], arrow="->", color="#ffffff", width=2.2, layer=MARK)
    for x, y, k in ((4.55, 5.35, "1"), (9.0, 2.35, "2"), (9.0, 1.15, "3")):
        c.circle((x, y), 0.23, fill="#ffffff", color=LINE, width=1.4, layer=MARK)
        words(c, x, y, k, gap=0)
    words(c, 4.25, 5.6, "scraped off", pos="left")
    words(c, 11.75, 4.4, ["some gets stuck", "in the plate above"], line=0.4)
    words(c, 11.4, 6.1, ["some comes", "back as gas"], pos="right", line=0.4)
    words(c, 10.95, 1.35, ["the rest goes", "on down"], pos="right", line=0.4)
    words(c, 2.4, 3.9, "plate with limestone", gap=0)
    words(c, 2.2, 2.0, "hot rock of the mantle", colour="mutedtext")
    says(c, W - 0.2, 0.33, "drawn, not to scale")


@figure("e4-13-line-of-the-turning-reaction", size=(FULL, 2.8), aspect="auto", kind="graph",
        alt="The pressure of carbon dioxide over limestone, silica and calcium silicate against the temperature from 25 to 627 degrees Celsius, on powers of ten. It rises from 0.00000006 bar over 1 bar at 285 degrees to 1000 bar. Above the line limestone is stable, below it the gas comes out.")
def turning(c):
    page(c, FULL, 2.8)
    box = (1.7, 1.3, W - 0.7, 6.4)
    lo, hi = -8, 4

    def at(t, p):
        return box[0] + (box[2] - box[0]) * t / 650, box[1] + (box[3] - box[1]) * (math.log10(p) - lo) / (hi - lo)

    pts = [at(t, pressure(t + 273.15)) for t in range(25, 626, 5)]
    c.path([*pts, (pts[-1][0], box[3]), (pts[0][0], box[3])], closed=True, color=None, width=0, fill=tint(CALC, 0.85), layer=BACK)
    c.path([*pts, (pts[-1][0], box[1]), (pts[0][0], box[1])], closed=True, color=None, width=0, fill=tint(MELT, 0.88), layer=BACK)
    for e, t in ((-8, r"$10^{-8}$"), (-6, r"$10^{-6}$"), (-4, r"$10^{-4}$"), (-2, "0.01"), (0, "1"), (2, "100"), (4, "10,000")):
        y = at(0, 10.0**e)[1]
        c.segment((box[0], y), (box[2], y), color="light", width=0.7, layer=BACK)
        words(c, box[0] - 0.1, y, t, pos="left", gap=1.5)
    for t in range(0, 601, 100):
        x = at(t, 1)[0]
        c.segment((x, box[1] - 0.08), (x, box[1]), width=0.8)
        words(c, x, box[1] - 0.32, str(t))
    c.path([(box[0], box[1]), (box[2] + 0.3, box[1])], arrow="->", width=1.0)
    c.path([(box[0], box[1]), (box[0], box[3] + 0.3)], arrow="->", width=1.0)
    c.path(pts, color=LINE, width=2.4, layer=MAIN)
    for t in (25, TURN - 273.15, 427):
        mark(c, *at(t, pressure(t + 273.15)))
    x, y = at(285, 1)
    words(c, x + 0.2, y - 0.22, "285 °C, 1 bar", pos="right")
    x, y = at(427, pressure(700.15))
    words(c, x + 0.2, y - 0.25, "427 °C, 44 bar", pos="right")
    words(c, at(150, 1)[0], at(0, 300)[1], ["the gas goes into the stone:", r"$\mathrm{CaCO_3 + SiO_2}$"], line=0.45)
    words(c, at(470, 1)[0], at(0, 1e-5)[1], ["the stone gives up the gas:", r"$\mathrm{CaSiO_3 + CO_2}$"], line=0.45)
    words(c, box[0] - 0.25, box[3] + 0.5, r"bar of carbon dioxide", pos="right", colour="mutedtext")
    words(c, (box[0] + box[2]) / 2, 0.55, "temperature in °C", colour="mutedtext")
    says(c, W - 0.2, 0.4, "computed")


@figure("e4-13-water-goes-down-too", size=(FULL, 2.8), aspect="auto", kind="drawing",
        alt="A sinking plate with blue drops in it. Many drops leave early, from pores and clay near the edge of the land. More leave at about 100 kilometres below a volcano, where the hot rock above melts. A few go on down in serpentine.")
def water(c):
    page(c, FULL, 2.8)
    top = 5.1
    c.path([(5.0, 4.0), (5.6, 4.85), (6.2, top), (W - 0.2, top), (W - 0.2, 4.0), (8.0, 3.3), (6.6, 3.3)], closed=True, color=LINE, width=1.0, fill=tint(CLAY, 0.65), layer=FILL)
    c.path([(5.0, 3.95), (6.6, 3.3), (8.0, 3.3), (W - 0.2, 4.0), (W - 0.2, 0.75), (9.9, 0.75)], closed=True, color=None, width=0, fill=tint(MELT, 0.8), layer=BACK)
    rect(c, 0.2, 4.0, 5.6, 4.75, colour=None, width=0, fill=tint(BLUE, 0.7), layer=BACK)
    c.path([(0.2, 2.6), (4.2, 2.6), (5.3, 2.3), (7.6, 0.75), (9.9, 0.75), (6.0, 3.6), (4.7, 4.0), (0.2, 4.0)], closed=True, color=LINE, width=1.0, fill=tint(METAL, 0.6), layer=MAIN)
    c.path([(0.2, 3.75), (4.6, 3.75), (5.85, 3.4), (9.5, 0.75), (9.9, 0.75), (6.0, 3.6), (4.7, 4.0), (0.2, 4.0)], closed=True, color=None, width=0, fill=tint(CALC, 0.5), layer=MAIN)
    for k in range(9):
        drop(c, 0.6 + 0.45 * k, 3.82, 0.07, layer=MARK)
    for k in range(6):
        drop(c, 0.8 + 0.7 * k, 3.05, 0.1, layer=MARK)
    for x, y in ((5.6, 2.75), (6.4, 2.2), (7.2, 1.65), (8.0, 1.1)):
        drop(c, x, y, 0.1, layer=MARK)
    for x, y in ((5.35, 3.8), (5.85, 3.65)):
        c.path([(x, y), (x + 0.2, y + 0.62)], arrow="->", color=BLUE, width=1.8, layer=MARK)
    for x, y in ((8.05, 2.25), (8.45, 1.95), (8.85, 1.65)):
        c.path([(x, y), (x + 0.35, y + 0.6)], arrow="->", color=BLUE, width=1.8, layer=MARK)
    c.path(soft([(8.6, 2.6), (9.3, 3.0), (9.9, 3.4), (10.2, 3.1), (9.6, 2.4), (9.0, 2.2)], closed=True), closed=True, color=MELT, width=1.2, fill=tint(MELT, 0.35), layer=MARK)
    volcano(c, 10.0, top, 1.6, 0.75)
    c.path([(10.0, 3.3), (10.0, top)], color=MELT, width=2.2, layer=MARK)
    words(c, 3.4, 5.6, ["water of pores and clay", "leaves early"], line=0.4)
    c.segment((4.7, 5.2), (5.4, 4.5), color=GREY, width=0.9, layer=MARK)
    words(c, 10.5, 2.9, ["the rock above", "gets wet", "and melts"], pos="right", line=0.4)
    words(c, 2.4, 2.2, "in green minerals like serpentine", colour="ink")
    words(c, 10.1, 1.15, ["some water goes on"], pos="right")
    c.path([(12.9, top - 0.05), (12.9, 1.65)], color=GREY, width=1.0, arrow="->", dash="dashed", layer=MARK)
    words(c, 12.75, 4.45, "about 100 km", pos="left")
    says(c, W - 0.2, 0.36, "drawn, not to scale")


@figure("e4-13-check-shell-in-the-slab", size=(FULL, 1.75), aspect="auto", kind="drawing",
        alt="A table with three plates: old and cold, young and warm, and one with much serpentine. The columns water, carbonate and what the volcano gets are empty.")
def plates(c):
    page(c, FULL, 1.75)
    rows = [("a plate that is", "its water", "its limestone", "gas for the volcano"), ("old and cold", None, None, None), ("young and warm", None, None, None), ("full of serpentine", None, None, None)]
    grid(c, 0.3, 4.1, (3.6, 2.7, 2.9, 3.5), rows, height=0.75)
    says(c, W - 0.2, 0.4, "our three plates")

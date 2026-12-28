"""E4, Chapter 13, opening and Section 13.1: a breath and where its carbon was, two wheels, the stores, the way of one atom, ten thousand dots, and the check on four addresses."""

import math

# names
from _e4_lng import (AIR, ALL, BACK, BIO, BLUE, CALC, CARBON, CLAY, COAL, FILL, FULL, GREY, LINE, MAIN, MARK, MELT, METAL, OLIV, PLAG, SAND, SEVEN, STORE, W, WRONG, arrow, atom,
                     card, cloud, cross, figure, grid, page, panel, powers, rect, says, shell, soft, tint, tree, volcano, words)
# end


def dinosaur(c, x, y, s=1.0, colour="#4D6B3C"):
    """A long neck, a body, a tail and four legs. The feet stand at y."""
    pts = [(-2.0, 0.75), (-1.2, 0.95), (-0.6, 1.25), (0.1, 1.3), (0.55, 1.35), (0.95, 2.0), (1.2, 2.55), (1.5, 2.62), (1.72, 2.45), (1.45, 2.33), (1.3, 2.1), (1.0, 1.3), (0.8, 0.75), (0.3, 0.55),
           (-0.45, 0.55), (-1.0, 0.72)]
    c.path(soft([(x + s * u, y + s * v) for u, v in pts], closed=True), closed=True, color=colour, width=1.0, fill=tint(colour, 0.3), layer=MAIN)
    for u in (-0.42, -0.12, 0.38, 0.64):
        rect(c, x + s * (u - 0.09), y, x + s * (u + 0.09), y + 0.75 * s, colour=colour, width=0.8, fill=tint(colour, 0.3), layer=MAIN)


@figure("e4-13-opening-one-breath", size=(FULL, 3.0), aspect="auto", kind="drawing",
        alt="Two pictures. Today: a face breathes out a small cloud with dark dots, the carbon atoms. A hundred million years ago: a dinosaur stands on land beside a sea, and nearly all of the same dots lie in the rock below the land and the sea.")
def breath(c):
    page(c, FULL, 3.0)
    H = 2.54 * 3.0
    panel(c, 0.2, 0.7, 5.0, H - 0.15, "today, one breath")
    c.circle((1.15, 3.9), 0.75, fill=tint(CLAY, 0.55), color=LINE, width=1.0, layer=MAIN)
    c.path(soft([(0.4, 4.1), (0.45, 4.85), (1.3, 4.95), (1.75, 4.5), (1.2, 4.5), (0.85, 4.1)], closed=True), closed=True, color=BIO, width=1.0, fill=tint(BIO, 0.3), layer=MARK)
    c.path([(1.86, 4.05), (2.04, 3.82), (1.84, 3.78)], color=LINE, width=1.0, fill=tint(CLAY, 0.55), layer=MAIN)
    c.circle((1.55, 4.1), 0.05, fill=LINE, color=None, width=0, layer=MARK)
    c.segment((1.6, 3.52), (1.84, 3.55), color=LINE, width=1.2, layer=MARK)
    c.path(soft([(0.45, 0.95), (0.55, 2.4), (0.95, 3.0), (1.45, 3.0), (1.85, 2.4), (1.95, 0.95)], closed=True), closed=True, color=LINE, width=1.0, fill=tint(PLAG, 0.4), layer=MAIN)
    cloud(c, 3.55, 3.85, 1.0)
    spots = [(2.75, 3.8), (3.1, 4.15), (3.2, 3.65), (3.5, 4.0), (3.75, 4.3), (3.8, 3.7), (4.15, 4.05), (4.3, 3.75)]
    for x, y in spots:
        atom(c, x, y, 0.09)
    words(c, 3.6, 2.45, ["700 billion billion", "atoms of carbon"], line=0.42)
    x0, x1 = 5.3, W - 0.2
    panel(c, x0, 0.7, x1, H - 0.15, "a hundred million years ago")
    a, b = x0 + 0.25, x1 - 0.25
    shore = [(a, 3.65), (8.9, 3.6), (9.7, 3.2), (10.4, 2.55), (b, 2.35)]
    c.path([(a, 0.95), *soft(shore), (b, 0.95)], closed=True, color=LINE, width=1.0, fill=tint(CALC, 0.7), layer=FILL)
    c.path([(9.6, 3.27), (b, 3.27), (b, 2.35), (10.4, 2.55), (9.9, 3.02)], closed=True, color=BLUE, width=0.8, fill=tint(BLUE, 0.75), layer=BACK)
    dinosaur(c, 8.2, 3.62, 0.9)
    tree(c, 6.2, 3.66, 1.4)
    for x, y in ((6.1, 2.9), (7.1, 2.35), (8.3, 2.8), (9.2, 2.2), (10.6, 1.9), (12.2, 1.6), (7.8, 1.4), (11.6, 2.05)):
        atom(c, x, y, 0.09)
    for u in (10.9, 11.8, 12.65):
        shell(c, u, 2.55, 0.17)
    words(c, 9.9, 1.35, "in stone: nearly all of them", gap=0)
    words(c, 11.55, 5.1, ["in the air, the sea", "and all living things:", "one of 1800"], line=0.42)
    says(c, W - 0.2, 0.33, "drawn, the numbers are computed")


@figure("e4-13-three-views-carbon-in-stone", size=(FULL, 2.3), aspect="auto", kind="three-views",
        alt="Three panels. What you see: a white cliff at the sea. The model: calcium ions and flat carbonate groups in rows, with a dark carbon atom in the middle of each group. In signs: calcium silicate and carbon dioxide become calcium carbonate and silica, and back.")
def views(c):
    page(c, FULL, 2.3)
    w = (W - 0.8) / 3
    xs = [0.2 + k * (w + 0.2) for k in range(3)]
    for x, t in zip(xs, ("what you see", "in the model", "in signs")):
        panel(c, x, 0.2, x + w, 5.6, t)
    x = xs[0]
    rect(c, x + 0.25, 0.5, x + w - 0.25, 1.5, colour=None, width=0, fill=tint(BLUE, 0.6), layer=FILL)
    c.path([(x + 0.25, 1.2), (x + 0.25, 4.0), (x + 1.2, 4.1), (x + 2.6, 3.85), (x + 2.75, 2.6), (x + 3.0, 1.2)], closed=True, color=LINE, width=1.0, fill="#FBFBF6", layer=MAIN)
    c.path([(x + 0.25, 4.0), (x + 1.2, 4.1), (x + 2.6, 3.85), (x + 2.6, 4.05), (x + 1.2, 4.3), (x + 0.25, 4.2)], closed=True, color=None, width=0, fill=tint(OLIV, 0.2), layer=MARK)
    for y in (1.75, 2.35, 2.95, 3.5):
        for k in range(5):
            c.circle((x + 0.55 + 0.47 * k, y + 0.05 * (k % 2)), 0.045, fill=COAL, color=None, width=0, layer=MARK)
    for k in range(4):
        c.path(soft([(x + 0.4 + 1.0 * k, 0.9), (x + 0.6 + 1.0 * k, 1.0), (x + 0.8 + 1.0 * k, 0.88)]), color="#ffffff", width=1.4, layer=MARK)
    x = xs[1]
    for i in range(3):
        for j in range(3):
            u, v = x + 0.75 + 1.25 * i + (0.55 if j % 2 else 0), 1.05 + 1.5 * j
            if u < x + w - 0.3:
                c.circle((u, v), 0.27, fill=tint(CALC, 0.45), color=CALC, width=1.0, layer=FILL)
                words(c, u, v, "Ca", gap=0)
            if j < 2:
                p, q = x + 1.35 + 1.25 * i - (0.0 if j % 2 else 0.05), v + 0.75
                if p < x + w - 0.4:
                    for a in (90, 210, 330):
                        ox, oy = p + 0.27 * math.cos(math.radians(a)), q + 0.27 * math.sin(math.radians(a))
                        c.segment((p, q), (ox, oy), color=LINE, width=1.6, layer=MAIN)
                        c.circle((ox, oy), 0.13, fill=tint(WRONG, 0.45), color=WRONG, width=0.8, layer=MARK)
                    atom(c, p, q, 0.11)
    x = xs[2] + w / 2
    words(c, x, 3.9, r"$\mathrm{CaSiO_3 + CO_2}$")
    c.path([(x - 0.12, 3.5), (x - 0.12, 2.6)], arrow="->", color=LINE, width=1.4)
    c.path([(x + 0.12, 2.6), (x + 0.12, 3.5)], arrow="->", color=LINE, width=1.4)
    words(c, x - 0.35, 3.05, "cool", pos="left", colour="mutedtext")
    words(c, x + 0.35, 3.05, "hot", pos="right", colour="mutedtext")
    words(c, x, 2.2, r"$\mathrm{CaCO_3 + SiO_2}$")
    words(c, x, 1.1, ["gas becomes stone,", "and stone gives gas"], line=0.42)


@figure("e4-13-two-wheels", size=(FULL, 3.0), aspect="auto", kind="drawing",
        alt="A small wheel on the rim of a large one. The small wheel turns between air, plants, soil and sea in years to thousands of years and holds 41 thousand billion tonnes of carbon. The large wheel goes through river, limestone, plate and volcano in hundreds of millions of years and holds 75 million billion tonnes.")
def wheels(c):
    page(c, FULL, 3.0)
    x, y, r = 9.9, 3.75, 2.75
    c.circle((x, y), r, fill=tint(CALC, 0.88), color=CALC, width=5.0, layer=FILL)
    X, Y, q = 4.75, 5.2, 1.15
    d = math.hypot(x - X, y - Y)
    X, Y = x - (x - X) * (r + q) / d, y - (y - Y) * (r + q) / d
    c.circle((X, Y), q, fill=tint(OLIV, 0.8), color=OLIV, width=4.0, layer=FILL)
    words(c, X, Y, ["air, plants,", "soil, sea"], line=0.42)
    for a, lines in ((62, "rivers"), (8, ["shells", "and mud"]), (-55, ["sinking", "plate"]), (-118, "volcano")):
        words(c, x + 0.74 * r * math.cos(math.radians(a)), y + 0.74 * r * math.sin(math.radians(a)), lines, line=0.38)
    words(c, x - 0.1, y + 0.1, [r"\textbf{the wheel of stone}", "75,000,000", "billion tonnes"], line=0.45)

    def turn(cx, cy, rr, a0, a1, colour):
        c.path([(cx + rr * math.cos(math.radians(a0 + (a1 - a0) * k / 24)), cy + rr * math.sin(math.radians(a0 + (a1 - a0) * k / 24))) for k in range(25)], arrow="->", color=colour, width=2.0, layer=MARK)

    turn(x, y, r + 0.3, 80, 25, CALC)
    turn(X, Y, q + 0.27, 230, 120, OLIV)
    words(c, 0.3, 4.85, ["fast: years to", "thousands of years,", "41,000 billion tonnes"], pos="right", line=0.42)
    words(c, 0.3, 1.6, ["slow: hundreds of", "millions of years"], pos="right", line=0.42)
    says(c, W - 0.2, 0.3, "drawn, stores from the table")


NAMES = {"carbonate-rock": ("limestone, chalk, marble", CALC), "kerogen": ("old plant and animal remains in rock", COAL), "sea": ("sea", BLUE), "fossil-fuels": ("coal, oil, gas", BIO),
         "land-life": ("plants and soil", OLIV), "air": ("air", AIR), "water-life": ("life in water", "#0E9F8E")}


@figure("e4-13-stores-to-scale", size=(FULL, 2.7), aspect="auto", kind="graph",
        alt="Seven stores of carbon on a scale of powers of ten in billion tonnes. Limestone 60 million, old remains in rock 15 million, sea 38,400, coal, oil and gas 4,130, plants and soil 2,000, air 720, life in water about 1.5.")
def stores(c):
    page(c, FULL, 2.7)
    box = (5.6, 1.25, W - 1.3, 6.55)
    at = powers(c, box, (1, 1e8), (1, 10), [(p, t) for p, t in ((0, "1"), (1, "10"), (2, "100"), (3, "1000"), (4, r"$10^4$"), (5, r"$10^5$"), (6, r"$10^6$"), (7, r"$10^7$"), (8, r"$10^8$"))], (),
                "billion tonnes of carbon, in powers of ten", minor=False)
    h = (box[3] - box[1]) / 7
    for k, s in enumerate(SEVEN):
        name, colour = NAMES[s]
        v = 1.5 if s == "water-life" else STORE[s]
        y = box[3] - (k + 0.5) * h
        x = at(v, 1)[0]
        rect(c, box[0], y - 0.26, x, y + 0.26, colour=colour, width=1.0, fill=tint(colour, 0.4), layer=FILL)
        words(c, box[0] - 0.15, y, name, pos="left", gap=0)
        words(c, x + 0.1, y, {"carbonate-rock": "60,000,000", "kerogen": "15,000,000", "water-life": "1 to 2"}.get(s, f"{v:,.0f}" if v > 9999 else f"{v:.0f}"), pos="right", gap=0,
              colour="ink")
    says(c, 0.2, 0.45, "measured and estimated", pos="right")


@figure("e4-13-where-was-your-carbon", size=(FULL, 3.0), aspect="auto", kind="particles",
        alt="A square of one hundred rows with one hundred small grains each. Most grains are teal and stand for carbon in limestone, a fifth are dark and stand for old remains in rock. Six dots are drawn large: five blue ones in the sea, one red one for all the rest.")
def dots(c):
    page(c, FULL, 3.0)
    x0, y0, s = 0.4, 0.45, 0.068
    n = {k: 1e4 * STORE[k] / ALL for k in SEVEN}
    assert round(n["carbonate-rock"] + n["kerogen"]) == 9994 and round(n["sea"], 1) == 5.1 and round(n["fossil-fuels"] + n["land-life"] + n["air"], 1) == 0.9 and round(n["kerogen"]) == 1999
    loose = {(17, 71): BLUE, (38, 22): BLUE, (55, 58): BLUE, (74, 12): BLUE, (86, 83): BLUE, (62, 90): OLIV}
    side = 100 * s
    rect(c, x0, y0, x0 + 0.8 * side, y0 + side, colour=None, width=0, fill=CALC, layer=BACK)
    rect(c, x0 + 0.8 * side, y0, x0 + side, y0 + side, colour=None, width=0, fill=COAL, layer=BACK)
    for k in range(101):
        c.segment((x0 + k * s, y0), (x0 + k * s, y0 + side), color="#ffffff", width=0.7, layer=FILL)
        c.segment((x0, y0 + k * s), (x0 + side, y0 + k * s), color="#ffffff", width=0.7, layer=FILL)
    for (i, j), colour in loose.items():
        c.circle((x0 + (i + 0.5) * s, y0 + (j + 0.5) * s), 0.13, fill=colour if colour == BLUE else WRONG, color="#ffffff", width=1.0, layer=MARK)
    x = 7.75
    for y, colour, r, t in ((6.3, CALC, 0.07, ["7995 grains: limestone", "and its relatives"]), (5.1, COAL, 0.07, ["1999 grains: old remains", "of life in rock"]), (3.9, BLUE, 0.13, ["5 dots: the sea"]),
                            (3.0, WRONG, 0.13, ["1 dot: coal, oil, gas, plants,", "soil and air together"])):
        c.circle((x, y), r, fill=colour, color=None, width=0, layer=MARK)
        words(c, x + 0.35, y, t, pos="right", line=0.42)
    words(c, x - 0.1, 1.75, ["All the air of the Earth is", "a tenth of the last dot."], pos="right", line=0.42)
    says(c, W - 0.2, 0.4, "counted from the table")


# the eight stations: name, time in years, middle of the station
STATIONS = [("air", 5), ("rain and stone", 1), ("river", 1), ("sea", 100000), ("shell", 1), ("limestone on the sea floor", 100000000), ("sinking plate", 10000000), ("volcano", 1)]
assert sum(t for _, t in STATIONS) == 110100009


@figure("e4-13-way-of-one-atom", size=(FULL, 3.0), aspect="auto", kind="drawing",
        alt="A landscape cut open, with eight stations for one atom of carbon: 1 air, 2 rain on stone, 3 river, 4 sea, 5 shell, 6 limestone on the sea floor, 7 the plate that sinks, 8 a volcano, and back to the air.")
def way(c):
    page(c, FULL, 3.0)
    sea = 4.6
    # the land at the right with a volcano, the sea at the left, the plate that sinks below the land
    c.path([(0.2, 0.75), (0.2, 2.5), (6.6, 2.5), (7.2, 2.35), (13.0, 0.75)], closed=True, color=None, width=0, fill=tint(MELT, 0.85), layer=BACK)
    rect(c, 0.2, 2.6, 7.6, sea, colour=None, width=0, fill=tint(BLUE, 0.78), layer=BACK)
    c.path([(7.0, 2.55), (7.6, 3.4), (8.0, 4.4), (8.5, sea + 0.15), (9.6, 5.0), (W - 0.2, 5.0), (W - 0.2, 0.75), (12.2, 0.75)], closed=True, color=LINE, width=1.0, fill=tint(CLAY, 0.65), layer=FILL)
    c.path([(0.2, 2.0), (6.6, 2.0), (7.3, 1.8), (10.4, 0.75), (11.7, 0.75), (7.5, 2.4), (6.8, 2.6), (0.2, 2.6)], closed=True, color=LINE, width=1.0, fill=tint(METAL, 0.55), layer=MAIN)
    c.path([(0.2, 2.6), (6.8, 2.6), (7.5, 2.4), (11.7, 0.75), (12.2, 0.75), (7.6, 2.62), (6.8, 2.85), (0.2, 2.85)], closed=True, color=CALC, width=0.9, fill=tint(CALC, 0.5), layer=MAIN)
    volcano(c, 12.0, 5.0, 2.0, 1.15)
    c.segment((12.0, 1.3), (12.0, 5.0), color=MELT, width=1.6, dash="dashed", layer=MARK)
    cloud(c, 9.35, 6.6, 0.8)
    for k in range(3):
        c.segment((9.0 + 0.3 * k, 6.1), (8.92 + 0.3 * k, 5.75), color=BLUE, width=1.4)
    c.path(soft([(10.2, 5.0), (9.5, 4.93), (8.9, 4.72), (8.3, 4.55)]), color=BLUE, width=3.0, layer=MARK)
    shell(c, 3.4, 3.9, 0.24)
    place = [(5.6, 6.3), (10.2, 5.35), (8.45, 5.05), (5.8, 3.75), (3.4, 3.35), (1.9, 2.72), (9.0, 1.9), (12.55, 5.45)]
    assert len(place) == len(STATIONS)
    for k, (x, y) in enumerate(place, 1):
        c.circle((x, y), 0.23, fill="#ffffff", color=CARBON, width=1.4, layer=MARK)
        words(c, x, y, str(k), gap=0)
    words(c, 5.3, 6.3, "air", pos="left")
    words(c, 5.5, 3.75, "sea", pos="left")
    words(c, 4.1, 3.07, "limestone", pos="right")
    words(c, 3.5, 1.4, "hot rock below", colour="mutedtext")
    words(c, 9.3, 2.15, "plate", pos="right")
    arrow(c, 5.95, 6.45, 8.4, 6.65, colour=GREY, width=1.4)
    arrow(c, 8.15, 4.9, 6.1, 3.95, colour=GREY, width=1.4)
    arrow(c, 3.1, 3.2, 2.15, 2.85, colour=GREY, width=1.4)
    arrow(c, 2.15, 2.62, 6.6, 2.62, colour=CARBON, width=1.4)
    c.path(soft([(12.1, 7.2), (11.6, 7.45), (7.0, 7.5), (5.9, 7.35), (5.65, 6.6)]), arrow="->", color=GREY, width=1.4, layer=MARK)
    says(c, W - 0.2, 0.36, "drawn, not to scale")


@figure("e4-13-error-only-leaves-and-breath", size=(FULL, 2.4), aspect="auto", kind="drawing",
        alt="Left: a ring of arrows between air, plants and animals and nothing else, crossed out. Right: the same small ring, with rivers that lead down to a large block of rock, and volcanoes that lead back.")
def error(c):
    page(c, FULL, 2.4)

    def ring_of_life(x, y):
        card(c, x - 0.75, y + 0.75, x + 0.75, y + 1.35, "air", colour=AIR)
        card(c, x - 2.1, y - 0.55, x - 0.5, y + 0.05, "plants", colour=OLIV)
        card(c, x + 0.5, y - 0.55, x + 2.1, y + 0.05, "animals", colour=BIO)
        arrow(c, x - 0.8, y + 0.8, x - 1.4, y + 0.15, colour=GREY, width=1.5)
        arrow(c, x - 0.4, y - 0.25, x + 0.42, y - 0.25, colour=GREY, width=1.5)
        arrow(c, x + 1.4, y + 0.15, x + 0.8, y + 0.8, colour=GREY, width=1.5)

    panel(c, 0.2, 0.25, 6.4, 5.85, r"\textbf{the whole cycle?}")
    ring_of_life(3.3, 2.6)
    cross(c, 5.95, 5.4, 0.2)
    panel(c, 6.7, 0.25, W - 0.2, 5.85, r"\textbf{the whole cycle}")
    m = (6.7 + W - 0.2) / 2
    ring_of_life(m, 3.75)
    rect(c, 7.0, 0.5, W - 0.5, 2.0, colour=CALC, width=1.2, fill=tint(CALC, 0.6), layer=FILL)
    words(c, m, 1.25, ["rock: 1800 times the carbon", "of air, sea and life"], line=0.45)
    arrow(c, 7.25, 3.9, 7.25, 2.1, colour=BLUE)
    words(c, 7.4, 2.55, "rivers, shells", pos="right")
    arrow(c, W - 0.75, 2.1, W - 0.75, 3.9, colour=MELT)
    words(c, W - 0.9, 2.55, "volcanoes", pos="left")


@figure("e4-13-check-which-store", size=(FULL, 1.9), aspect="auto", kind="drawing",
        alt="A table with four carbon atoms: in the sugar of an apple, in a stair of marble, in the hydrogencarbonate of sea water, in the fuel of a car. The columns for the store, its size and the wheel are empty.")
def which(c):
    page(c, FULL, 1.9)
    rows = [("a carbon atom in", "which store?", "how large?", "which wheel?"), ("the sugar of an apple", None, None, None), ("a stair of marble", None, None, None),
            ("the hydrogencarbonate of sea water", None, None, None), ("petrol, the fuel of a car", None, None, None)]
    grid(c, 0.3, 4.5, (5.3, 2.5, 2.4, 2.55), rows, height=0.72)
    says(c, W - 0.2, 0.4, "our four atoms")

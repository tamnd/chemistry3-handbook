"""E4, Chapter 13, Section 13.3: a plume seen from a satellite, one number of many authors, what goes down and what comes up, and the check on ranges."""

# names
from _e4_lng import (AIR, BACK, BLUE, CALC, C_IN_CO2, CLAY, COAL, FILL, FLOW, FULL, GREY, LINE, MAIN, MARK, MELT, METAL, OLIV, PLAG, RIGHT, W, WRONG, arrow, card, dot, figure, mark, page, panel,
                     rect, says, tint, volcano, words)
# end


@figure("e4-13-a-plume-from-above", size=(FULL, 2.9), aspect="auto", kind="drawing",
        alt="A satellite looks down on the plume of a volcano and measures sulfur dioxide by the ultraviolet light that comes back from the ground. At the crater a sensor measures the ratio of carbon dioxide to sulfur dioxide. The product is the carbon dioxide of the volcano.")
def plume(c):
    page(c, FULL, 2.9)
    H = 2.54 * 2.9
    c.path([(0.2, 0.7), (0.2, 1.5), (7.8, 1.5), (7.8, 0.7)], closed=True, color=None, width=0, fill=tint(CLAY, 0.65), layer=BACK)
    volcano(c, 2.0, 1.5, 2.8, 1.7, smoke=False)
    for x, y, r in ((2.1, 3.45, 0.2), (2.45, 3.7, 0.28), (2.95, 3.85, 0.33), (3.55, 3.95, 0.38), (4.25, 4.0, 0.42), (5.0, 4.0, 0.45), (5.8, 3.95, 0.45)):
        c.circle((x, y), r, fill=tint(MELT, 0.6), color=None, width=0, layer=FILL)
    # the satellite and the light
    X, Y = 5.4, H - 0.75
    rect(c, X - 0.3, Y - 0.2, X + 0.3, Y + 0.25, colour=LINE, width=1.2, fill=tint(METAL, 0.5), layer=MARK)
    for s in (-1, 1):
        rect(c, X + s * 0.42 if s > 0 else X - 1.25, Y - 0.1, X + 1.25 if s > 0 else X - 0.42, Y + 0.15, colour=LINE, width=1.0, fill=tint(BLUE, 0.4), layer=MARK)
    c.path([(X, Y - 0.25), (3.7, 1.5), (7.1, 1.5)], closed=True, color=None, width=0, fill=tint("#7C3AED", 0.85), layer=BACK)
    c.path([(5.15, 1.55), (5.35, Y - 0.35)], arrow="->", color="#7C3AED", width=1.8, layer=MAIN)
    words(c, 5.4, 1.1, "ultraviolet light", gap=0)
    c.circle((1.72, 3.32), 0.09, fill=WRONG, color=None, width=0, layer=MARK)
    c.segment((1.3, 4.45), (1.68, 3.42), color=GREY, width=0.9, layer=MARK)
    words(c, 1.55, 4.75, "sensor at the crater", gap=0)
    x0, x1 = 8.1, W - 0.2
    card(c, x0, 5.45, x1, 6.95, [r"from above: $\mathrm{SO_2}$", "1000 tonnes a day"], colour="#7C3AED", line=0.5)
    words(c, (x0 + x1) / 2, 5.13, "times")
    card(c, x0, 3.3, x1, 4.8, ["at the crater: 2 molecules", r"$\mathrm{CO_2}$ for one of $\mathrm{SO_2}$"], colour=WRONG, line=0.5)
    words(c, (x0 + x1) / 2, 2.98, "gives")
    card(c, x0, 1.15, x1, 2.65, [r"$\mathrm{CO_2}$ of this volcano:", "1370 tonnes a day"], colour=RIGHT, line=0.5)
    assert round(1000 * 2 * 44.009 / 64.06, -1) == 1370
    says(c, W - 0.2, 0.33, "invented volcano")


F = {k: FLOW[k] for k in FLOW}
ROWS = [("older sums, lowest and highest", None, 66, 540, GREY), ("quiet volcanoes, Werner", 88, 67, 109, PLAG), ("33 plumes, 1954 to 2011", 59.7, None, None, METAL),
        ("quiet volcanoes, Fischer", 51.3, 45.6, 57, PLAG), ("the 91 strongest, Aiuppa", 38.7, 35.8, 41.6, MELT)]
assert (F["older-sums"]["low"], F["older-sums"]["high"], F["plumes-33"]["value"]) == (66, 540, 59.7)
for _name, _key in (("quiet volcanoes, Werner", "quiet-werner"), ("quiet volcanoes, Fischer", "quiet"), ("the 91 strongest, Aiuppa", "strongest-91")):
    _r = next(r for r in ROWS if r[0] == _name)
    assert abs(_r[2] - (F[_key]["value"] - F[_key]["plus_minus"])) < 0.05 and abs(_r[3] - (F[_key]["value"] + F[_key]["plus_minus"])) < 0.05


@figure("e4-13-one-number-many-authors", size=(FULL, 2.6), aspect="auto", kind="graph",
        alt="Five estimates of the carbon dioxide from volcanoes in million tonnes a year. Older sums from 66 to 540. Werner 88 plus or minus 21. Thirty-three plumes 59.7. Fischer 51.3 plus or minus 5.7. The 91 strongest volcanoes 38.7 plus or minus 2.9.")
def authors(c):
    page(c, FULL, 2.6)
    b0, b1, y0, y1 = 5.4, W - 0.6, 1.25, 5.95
    px = lambda v: b0 + (b1 - b0) * v / 550  # noqa: E731
    for v in range(0, 501, 100):
        c.segment((px(v), y0), (px(v), y1), color="light", width=0.8, layer=BACK)
        words(c, px(v), y0 - 0.32, str(v))
    c.path([(b0, y0), (b1 + 0.2, y0)], arrow="->", width=1.0)
    h = (y1 - y0) / len(ROWS)
    for k, (name, v, lo, hi, colour) in enumerate(ROWS):
        y = y1 - (k + 0.5) * h
        words(c, b0 - 0.2, y, name, pos="left", gap=0)
        if lo is not None:
            rect(c, px(lo), y - 0.16, px(hi), y + 0.16, colour=colour, width=1.0, fill=tint(colour, 0.45), layer=FILL)
        if v is not None:
            dot(c, px(v), y, r=0.085)
        t = "66 to 540" if v is None else f"{v:g}"
        words(c, px(hi or v) + 0.15 if k else px(300), y + (0.4 if not k else 0), t, pos="right" if k else "center", gap=0)
    words(c, (b0 + b1) / 2, 0.45, "million tonnes of carbon dioxide a year", colour="mutedtext")
    says(c, 0.2, 0.45, "measured in part", pos="right")


# Kelemen and Manning 2015 (18 to 43 above plates, 8 to 42 ridges and islands, from 4 diffuse) with the lower value of Aiuppa for the arcs and the soils of Fischer
UP = [("volcanoes above plates", 7.4, 43, MELT), ("ridges and ocean islands", 8, 42, WRONG), ("soils, springs, lakes", 4, 25.4, CLAY)]
assert abs(FLOW["soils-and-lakes"]["value"] * C_IN_CO2 - 25.4) < 0.05 and FLOW["arc-volcanoes"]["value"] - FLOW["arc-volcanoes"]["plus_minus"] == 7.4
assert (FLOW["trenches"]["low"], FLOW["trenches"]["high"]) == (40, 114)


@figure("e4-13-down-and-up", size=(FULL, 2.7), aspect="auto", kind="graph",
        alt="Bars in million tonnes of carbon a year. Down with the plates: 40 to 114. Up: volcanoes above plates 7 to 43, ridges and ocean islands 8 to 42, soils, springs and lakes 4 to 25. The sum of what comes up: 19 to 110.")
def down_up(c):
    page(c, FULL, 2.7)
    b0, b1, y0, y1 = 5.4, W - 0.6, 1.25, 6.15
    px = lambda v: b0 + (b1 - b0) * v / 125  # noqa: E731
    for v in range(0, 121, 20):
        c.segment((px(v), y0), (px(v), y1), color="light", width=0.8, layer=BACK)
        words(c, px(v), y0 - 0.32, str(v))
    c.path([(b0, y0), (b1 + 0.2, y0)], arrow="->", width=1.0)
    lo, hi = sum(r[1] for r in UP), sum(r[2] for r in UP)
    assert (round(lo), round(hi)) == (19, 110)
    rows = [("down with the plates", 40, 114, CALC), *UP, ("up, all together", lo, hi, LINE)]
    h = (y1 - y0) / len(rows)
    for k, (name, a, b, colour) in enumerate(rows):
        y = y1 - (k + 0.5) * h
        words(c, b0 - 0.2, y, name if 0 < k < 4 else r"\textbf{" + name + "}", pos="left", gap=0)
        rect(c, px(a), y - 0.22, px(b), y + 0.22, colour=colour, width=1.2, fill=tint(colour, 0.5), layer=FILL)
        words(c, (px(a) + px(b)) / 2, y, f"{a:.0f} to {b:.0f}", gap=0)
    for y in (y1 - h, y1 - 4 * h):
        c.segment((0.3, y), (b1, y), color=GREY, width=0.8, dash="dashed")
    words(c, (b0 + b1) / 2, 0.45, "million tonnes of carbon a year", colour="mutedtext")
    says(c, 0.2, 0.45, "computed by several groups", pos="right")


@figure("e4-13-check-which-range", size=(FULL, 1.9), aspect="auto", kind="graph",
        alt="Three ranges on one axis. A from 3 to 8, B from 6 to 15, C from 20 to 30.")
def ranges(c):
    page(c, FULL, 1.9)
    b0, b1, y0, y1 = 1.4, W - 0.8, 1.2, 4.5
    px = lambda v: b0 + (b1 - b0) * v / 32  # noqa: E731
    for v in range(0, 31, 5):
        c.segment((px(v), y0), (px(v), y1), color="light", width=0.8, layer=BACK)
        words(c, px(v), y0 - 0.32, str(v))
    c.path([(b0, y0), (b1 + 0.2, y0)], arrow="->", width=1.0)
    for y, name, a, b, colour in ((3.95, "A", 3, 8, CALC), (2.85, "B", 6, 15, MELT), (1.75, "C", 20, 30, PLAG)):
        words(c, b0 - 0.35, y, r"\textbf{" + name + "}")
        rect(c, px(a), y - 0.22, px(b), y + 0.22, colour=colour, width=1.2, fill=tint(colour, 0.5), layer=FILL)
        words(c, px(b) + 0.15, y, f"{a} to {b}", pos="right", gap=0)
    says(c, W - 0.2, 0.36, "invented flows")

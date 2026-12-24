"""E2, Chapter 1, Section 2: the tub, water in the air, residence times, and the account of methane."""

import csv
import os

from _e2_01 import (
    AIR,
    FINE,
    FULL,
    GREY,
    INK,
    SOIL,
    STUFF,
    WATER,
    Plot,
    figure,
    flow,
    lines,
    math,
    page,
    sign,
    tap,
    tint,
    tub,
    words,
)

BUDGET = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "data", "E2", "methane-budget", "extract", "budget.csv")

GROUPS = (("wetlands_lakes_rivers", "wetlands, lakes, rivers"), ("other_natural", "other natural sources"), ("farming_waste", "farming and waste"),
          ("fossil_fuels", "coal, oil and gas"), ("burning", "burning of wood"))


def rows(way):
    """The rows of one way (from below, from above) of the paper: (row, kind) -> (mean, lowest, highest)."""
    out = {}
    with open(BUDGET, encoding="utf-8") as f:
        for r in csv.DictReader(line for line in f if not line.startswith("#")):
            if r["way"] == way and r["period"].startswith("2010"):
                low, high = (float(r[k]) if r[k] else None for k in r if k.startswith(("low", "high")))
                out[r["row"]] = (float(r["mean_Tg_per_year"]), low, high)
    return out


@figure("e2-01-tap-and-drain", size=(FULL, 2.5), kind="drawing",
        alt="Three tubs with the same stream from the tap. In the first the water is low and a thin arrow leaves by the hole. In the second the water is higher and the arrow wider. In the third it is highest, and the arrow out is as wide as the arrow in.")
def tubs(c):
    page(c, FULL, 2.5)
    for k, (level, name) in enumerate(((0.2, "just opened"), (0.5, "later"), (0.8, "steady state"))):
        x = 0.7 + 4.4 * k
        tap(c, x + 1.4, 5.3)
        flow(c, (x + 1.4, 5.2), (x + 1.4, 4.2), 0.4, color=WATER)
        tub(c, x, 2.1, x + 2.8, 4.0, level, hole=0.5)
        flow(c, (x + 1.4, 2.0), (x + 1.4, 1.05), 0.4 * level / 0.8, source=False, color=WATER)
        words(c, x + 1.4, 0.45, name)
        if k:
            c.segment((x - 0.15, 2.1 + 1.9 * (0.2, 0.5)[k - 1]), (x + 0.35, 2.1 + 1.9 * (0.2, 0.5)[k - 1]), color=GREY, width=1.0, dash="dashed")
    words(c, 11.35, 4.7, "in", WATER, pos="right")
    words(c, 11.35, 1.55, "out", WATER, pos="right")


@figure("e2-01-water-in-the-air", size=(FULL, 2.7), kind="graph",
        alt="Two columns on one scale of millimetres. Left a thin layer of 24 millimetres, the water in the air. Right a tall column of 1000 millimetres, the rain of a year. Marks on the tall column cut it into about forty pieces of the size of the thin layer.")
def water(c):
    page(c, FULL, 2.7)
    p = Plot(c, (1.9, 1.05, 12.6, 6.0), (0, 10), (0, 1000))
    p.axes((), (0, 200, 400, 600, 800, 1000), ylabel="height of the water in mm")
    for x, h in ((1.7, 24), (6.1, 1000)):
        a, b = p.at(x - 0.8, 0), p.at(x + 0.8, h)
        c.polygon([a, (b[0], a[1]), b, (a[0], b[1])], fill=tint(WATER, 0.6), color=WATER, width=1.0)
    for k in range(1, 42):
        if 24 * k < 1000:
            c.segment(p.at(5.3, 24 * k), p.at(6.9, 24 * k), color=WATER, width=0.5)
    p.text(1.7, -80, "store: water in the air")
    p.text(6.1, -80, "flow: rain of one year")
    p.text(1.7, 95, r"\textbf{24 mm}", WATER)
    p.text(7.15, 940, r"\textbf{1000 mm}", WATER, pos="right")
    lines(c, *p.at(7.15, 640), ["Each strip is one filling", "of the air. The air is filled", "about 41 times in a year:", r"once in \textbf{8.9 days}."], step=0.5)


@figure("e2-01-five-residence-times", size=(FULL, 2.7), kind="graph",
        alt="Bars on a scale of powers of ten in days. Sea salt half a day, sulfate and dust 4 days, water 8.9 days, mercury about 6 months, methane 9.1 years, CFC-11 52 years. Dashed lines mark a week and a year.")
def five(c):
    page(c, FULL, 2.7)
    x0, x1, lo, hi = 3.3, 12.9, -1.0, 5.0
    at = lambda d: x0 + (math.log10(d) - lo) / (hi - lo) * (x1 - x0)
    rows = (("sea salt", 0.5, "half a day", WATER), ("sulfate, dust", 4, "4 days", STUFF), ("water", 8.9, "8.9 days", WATER), ("mercury", 182, "6 months", STUFF), ("methane", 9.1 * 365.25, "9.1 years", STUFF),
            ("CFC-11", 52 * 365.25, "52 years", STUFF))
    top, step = 5.75, 0.72
    for days, name in ((7, "a week"), (365.25, "a year")):
        c.segment((at(days), 1.25), (at(days), 6.15), color=GREY, width=0.8, dash="dashed")
        words(c, at(days), 6.45, name, size=FINE)
    for k, (name, days, said, ink) in enumerate(rows):
        y = top - k * step
        words(c, x0 - 0.2, y, name, pos="left")
        c.polygon([(x0, y - 0.2), (at(days), y - 0.2), (at(days), y + 0.2), (x0, y + 0.2)], fill=tint(ink, 0.55), color=ink, width=1.0)
        if days not in (0.5, 8.9):
            words(c, at(days) - 0.15, y, said, pos="left")
        else:
            words(c, at(days) + 0.15, y, said, pos="right")
    c.segment((x0, 1.25), (x1, 1.25), color=INK, width=0.8)
    c.segment((x0, 1.25), (x0, 6.1), color=INK, width=0.8)
    for e in range(-1, 6):
        c.segment((at(10.0 ** e), 1.16), (at(10.0 ** e), 1.25), color=INK, width=0.6)
        words(c, at(10.0 ** e), 0.9, {-1: "0.1", 0: "1", 1: "10", 2: "100", 3: "1000", 4: "10,000", 5: "100,000"}[e], size=FINE, tick=True)
    words(c, (x0 + x1) / 2, 0.42, "residence time in days, a scale of powers of ten")


@figure("e2-01-check-stay", size=(FULL, 2.1), kind="graph",
        alt="Two boxes with bars on one scale. The bar of box A has a height of 40, that of box B 120. Arrows of the same width, 10 a day, go into and out of each.")
def stay(c):
    page(c, FULL, 2.1)
    for x, name, m in ((1.6, "A", 40), (8.3, "B", 120)):
        p = Plot(c, (x + 1.35, 0.95, x + 3.15, 4.7), (0, 1), (0, 125))
        a, b = p.at(0, 0), p.at(1, 125)
        c.polygon([a, (b[0], a[1]), b, (a[0], b[1])], fill="white", color=INK, width=1.2)
        d = p.at(1, m)
        c.polygon([a, (d[0], a[1]), d, (a[0], d[1])], fill=tint(STUFF, 0.75), color=STUFF, width=1.0)
        words(c, x + 2.25, 0.5, rf"box {name}")
        words(c, x + 2.25, d[1] - 0.35, rf"\textbf{{{m}}}")
        y = 1.6
        flow(c, (x - 0.1, y), (x + 1.25, y), 0.28, text="10 a day")
        flow(c, (x + 3.25, y), (x + 4.6, y), 0.28, source=False, text="10 a day")


@figure("e2-01-methane-account", size=(FULL, 3.3), kind="drawing",
        alt="A box, the air, with a store of 5033 teragrams of methane. Five arrows with full heads come in from the left: wetlands 165, other natural sources 43, farming and waste 228, coal, oil and gas 115, burning 27. Two arrows with open heads leave to the right: destroyed in the air 521, taken by soils 35. The box grows by 21 a year.")
def account(c):
    page(c, FULL, 3.3)
    data, k = rows("above"), 0.0042                     # centimetres for 1 Tg a year
    c.rounded_rect(7.0, 1.0, 9.9, 7.3, 0.16, color=AIR, width=1.5, fill=tint(AIR, 0.92))
    sign(c, "air", 8.45, 6.6, 0.42)
    lines(c, 8.45, 5.5, ["methane", "in the air:", r"\textbf{5033 Tg}"], pos="center", step=0.5)
    c.arrow((8.45, 2.2), (8.45, 3.4), color=INK, width=1.4)
    lines(c, 8.45, 1.85, ["grows by 21"], pos="center")
    said = lambda r: f"{r[0]:g}" + (f" [{r[1]:g} to {r[2]:g}]" if r[1] != r[2] else "")
    y = 6.75
    for row, name in GROUPS:
        r = data[row]
        flow(c, (5.15, y), (6.95, y), k * r[0])
        words(c, 5.0, y + 0.22, name, pos="left")
        words(c, 5.0, y - 0.22, said(r), STUFF, pos="left")
        y -= 1.22
    for y, row, one, two in ((5.0, "destroyed_in_air", "destroyed", "in the air"), (1.9, "soils", "taken up", "by soils")):
        r = data[row]
        flow(c, (9.95, y), (11.55, y), k * r[0], source=False)
        lines(c, 11.75, y + 0.45, [one, two, rf"\textcolor[RGB]{{190,18,60}}{{{r[0]:g}}}"], step=0.44)
        if r[1] != r[2]:
            words(c, 11.75, y - 0.87, f"[{r[1]:g} to {r[2]:g}]", STUFF, pos="right", size=FINE)
    words(c, 3.0, 0.5, "sources, in Tg a year", STUFF)
    words(c, 11.7, 0.5, "sinks, in Tg a year", STUFF)


@figure("e2-01-the-gap-in-a-budget", size=(FULL, 3.4), kind="graph",
        alt="Pairs of level bars. The sum from below is 669 and from above 575 teragrams a year. Below that five groups. For wetlands the bar from below is 248 and the one from above 165. For the other groups the two bars are nearly equal. Thin lines show the ranges, and the longest ones are at the bars from below of the sum and of the wetlands.")
def gap(c):
    page(c, FULL, 3.4)
    p = Plot(c, (4.4, 1.15, 13.0, 8.0), (0, 900), (0, 1))
    p.axes((0, 200, 400, 600, 800), xlabel="methane in Tg a year", left=True)
    below, above = rows("below"), rows("above")
    y = 7.55
    for i, (row, name) in enumerate((("sources", "sum of the sources"), *GROUPS)):
        words(c, 4.2, y - 0.17, rf"\textbf{{{name}}}" if i == 0 else name, pos="left")
        for d, data, ink, fill in ((0, below, SOIL, tint(SOIL, 0.55)), (-0.36, above, AIR, "white")):
            m, low, high = data[row]
            a, b = p.at(0, 0)[0], p.at(m, 0)[0]
            c.polygon([(a, y + d - 0.15), (b, y + d - 0.15), (b, y + d + 0.15), (a, y + d + 0.15)], fill=fill, color=ink, width=1.1)
            u, v = p.at(low, 0)[0], p.at(high, 0)[0]
            c.segment((u, y + d), (v, y + d), color=INK, width=0.8)
            for e in (u, v):
                c.segment((e, y + d - 0.09), (e, y + d + 0.09), color=INK, width=0.8)
        y -= 1.32 if i == 0 else 1.02
    c.segment((4.4, 6.72), (13.0, 6.72), color=GREY, width=0.6, dash="dashed")
    for y, words_, ink, fill in ((3.2, "from below: counted", SOIL, tint(SOIL, 0.55)), (2.7, "from above: from the air", AIR, "white")):
        c.polygon([(8.7, y - 0.15), (9.2, y - 0.15), (9.2, y + 0.15), (8.7, y + 0.15)], fill=fill, color=ink, width=1.1)
        words(c, 9.35, y, words_, pos="right")

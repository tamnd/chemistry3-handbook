"""I1, Chapter 9, section 9.5: the way of phosphorus, the flows of one year, the lake of 1973, and the years of rock."""

import csv
import math
import os

import numpy as np
from chb.figlib import FULL, figure
from chb.figlib import physics as ph

from _i1_09 import (
    DATA,
    FINE,
    MARK,
    PAPER,
    ROCK,
    UP,
    P,
    bar,
    leaf,
    page,
    panel,
    rect,
    tint,
)

COLOURS = "real"   # dark mode of the site keeps them

EARTH, GREEN, BLUE, LOST = "#C9B08A", "#6B8E23", "#5B9BC8", "#C96F4A"

with open(os.path.join(DATA.HERE, "extract", "flows.csv"), encoding="utf-8") as _f:
    FLOW = {r["flow"]: float(r["Mt_P"]) for r in csv.DictReader(_f)}


@figure("i1-09-rock-to-plate", size=(FULL, 2.9), kind="story",
        alt="Six small pictures joined by arrows. A mine, a step cut into brown rock with a digger; a factory with two chimneys; a field with "
            "green plants; a plate with bread and beans; a river; and the floor of the sea with layers. A dashed arrow goes back from the sea "
            "to the mine: millions of years.")
def way(c):
    page(c, FULL, 2.9)
    w, h = 3.7, 2.35
    xs, ys = (0.1, 4.88, 9.66), (4.6, 0.95)
    at = [(xs[0], ys[0]), (xs[1], ys[0]), (xs[2], ys[0]), (xs[2], ys[1]), (xs[1], ys[1]), (xs[0], ys[1])]
    names = ("mine", "factory", "field", "plate", "river", "floor of the sea")
    for (x, y), name in zip(at, names, strict=True):
        panel(c, x, y, x + w, y + h)
        c.text((x + w / 2, y - 0.06), name, pos="below", gap=2, size="small")
    x, y = at[0]                                                         # the mine: a bench in the rock and a digger
    c.polygon([(x, y), (x + w, y), (x + w, y + 0.45), (x + 1.95, y + 0.45), (x + 1.75, y + 1.05), (x + 1.05, y + 1.05), (x + 0.85, y + 1.65), (x, y + 1.65)],
              fill=EARTH, width=0.8)
    c.path([(x, y + 1.35), (x + 0.95, y + 1.35)], color="#8A6B42", width=1.2)
    c.path([(x, y + 0.75), (x + 1.85, y + 0.75)], color="#8A6B42", width=1.2)
    c.rounded_rect(x + 2.45, y + 0.47, x + 3.35, y + 0.68, 0.1, fill="#4B5563", width=0.6)
    rect(c, x + 2.6, y + 0.7, x + 3.25, y + 1.15, fill="#F2B632", color="ink", width=0.7)
    c.path([(x + 2.65, y + 1.0), (x + 2.25, y + 1.55), (x + 1.95, y + 0.85)], color="#B07D12", width=2.4)
    c.polygon([(x + 1.98, y + 0.92), (x + 1.78, y + 0.72), (x + 2.1, y + 0.6)], fill="#4B5563", width=0.5)
    x, y = at[1]                                                         # the factory
    for q in (2.35, 2.95):
        rect(c, x + q, y + 0.3, x + q + 0.3, y + 1.8, fill="#B8BEC6", color="ink", width=0.7)
    c.polygon([(x + 0.4, y + 0.3), (x + 2.2, y + 0.3), (x + 2.2, y + 1.0), (x + 1.6, y + 1.35), (x + 1.6, y + 1.0), (x + 1.0, y + 1.35),
               (x + 1.0, y + 1.0), (x + 0.4, y + 1.35)], fill="#D8C7B8", width=0.8)
    for q in (0.65, 1.2, 1.75):
        rect(c, x + q, y + 0.55, x + q + 0.28, y + 0.8, fill="#8FB7D3", color="ink", width=0.5)
    c.segment((x, y + 0.3), (x + w, y + 0.3), width=0.9)
    x, y = at[2]                                                         # the field
    rect(c, x, y, x + w, y + 0.5, fill=EARTH, color=None)
    for i in range(6):
        leaf(c, x + 0.4 + 0.58 * i, y + 0.5, 1.15)
    x, y = at[3]                                                         # the plate
    m = np.array([x + w / 2, y + 1.15])
    ring = [(m[0] + 1.35 * math.cos(t), m[1] + 0.85 * math.sin(t)) for t in np.linspace(0, 2 * math.pi, 60)]
    c.path(ring, closed=True, fill="white", width=1.0)
    c.path([(m[0] + 0.7 * (q[0] - m[0]), m[1] + 0.7 * (q[1] - m[1])) for q in ring], closed=True, fill="#F4F4F2", color="muted", width=0.6)
    c.rounded_rect(m[0] - 0.78, m[1] - 0.18, m[0] - 0.05, m[1] + 0.4, 0.18, fill="#C98A45", width=0.7)
    for dx, dy in ((0.2, 0.2), (0.45, 0.02), (0.18, -0.15), (0.6, 0.28), (0.45, -0.3), (-0.1, -0.35)):
        c.circle((m[0] + dx, m[1] + dy), 0.11, fill="#8C2F1B", width=0.5)
    x, y = at[4]                                                         # the river
    rect(c, x, y, x + w, y + 1.55, fill="#A9C27B", color=None)
    c.polygon([(x + 0.5, y), (x + 1.35, y + 0.6), (x + 1.2, y + 1.0), (x + 1.85, y + 1.55), (x + 2.1, y + 1.55), (x + 1.65, y + 1.0),
               (x + 2.1, y + 0.6), (x + 1.7, y)], fill=BLUE, color=None)
    x, y = at[5]                                                         # the floor of the sea
    rect(c, x, y, x + w, y + 1.95, fill=BLUE, color=None)
    for i, colour in enumerate(("#B4986E", "#C9B08A", "#DCC8A2")):
        rect(c, x, y + 0.2 * i, x + w, y + 0.2 * (i + 1), fill=colour, color=None)
    for dx, dy in ((0.6, 1.5), (1.2, 1.0), (1.9, 1.35), (2.6, 0.95), (3.1, 1.5)):
        c.circle((x + dx, y + dy), 0.05, fill="white", color=None)
        c.arrow((x + dx, y + dy - 0.08), (x + dx, y + dy - 0.35), color="white", width=0.8)
    for x, y in at:
        rect(c, x, y, x + w, y + h, color="muted", width=0.8)
    for a, b in ((0, 1), (1, 2), (3, 4), (4, 5)):
        s = 1 if a < 3 else -1
        x0 = at[a][0] + (w if s > 0 else 0)
        yy = at[a][1] + h / 2
        c.arrow((x0 + 0.1 * s, yy), (x0 + 0.98 * s, yy), color=MARK, width=2.0)
    c.arrow((at[2][0] + w - 0.5, ys[0] - 0.12), (at[2][0] + w - 0.5, ys[1] + h + 0.08), color=MARK, width=2.0)
    c.arrow((0.45, ys[1] + h + 0.08), (0.45, ys[0] - 0.12), color="muted", width=1.6, dash="dashed")
    c.text((6.73, 3.68), "from the sea back to rock: millions of years", pos="center", gap=0, size=FINE, color="muted")


@figure("i1-09-where-the-phosphorus-goes", size=(FULL, 3.2), kind="graph",
        alt="Six bars, each shorter than the one before: mined 100, made to fertilizer 85, on the fields 80 and 46 more from manure, harvested "
            "40, in food 23, eaten 17. Beside the bars is what leaves between two of them: 15 to feed and other products, 5 on the way, 86 stays "
            "in the soil or leaves the field, 17 to animals and other losses, 6 thrown away.")
def flows(c):
    page(c, FULL, 3.2)
    f = {k: 100 * v / FLOW["mined"] for k, v in FLOW.items()}
    food = f["crops to food"] + f["animals to food"]
    rows = [("in the mined rock", f["mined"], 100), ("in fertilizer", f["to fertilizer"], 85), ("on the fields", f["fertilizer to fields"], 80),
            ("in the harvest", f["harvested"], 40), ("in food", food, 23), ("eaten", f["eaten"], 17)]
    lost = [(15, "feed and other products"), (5, "lost on the way"), (86, "stays in the soil or leaves the field"), (17, "animals, seed, stores"),
            (6, "thrown away")]
    x0, k, y0, d = 3.35, 0.0515, 7.35, 1.28
    for i, (name, v, printed) in enumerate(rows):
        assert abs(v - printed) < 0.6
        y = y0 - d * i
        c.text((x0 - 0.15, y), name, pos="left", gap=0, size="small")
        bar(c, x0, y - 0.24, x0 + k * v, y + 0.24, P)
        c.label((x0 + k * v - 0.1, y), str(printed), pos="left", gap=0, size="small")
        whole = v
        if name == "on the fields":
            manure = f["manure to fields"]
            assert round(manure) == 46
            bar(c, x0 + k * v, y - 0.24, x0 + k * (v + manure), y + 0.24, "#D9C39A")
            c.label((x0 + k * (v + manure / 2), y), r"46\text{ manure}", pos="center", gap=0, size=FINE)
            whole = v + manure
        if i < 5:
            out = whole - rows[i + 1][1]
            assert abs(out - lost[i][0]) < 0.75
            yy = y - d / 2
            c.arrow((x0 + 0.3, y - 0.27), (x0 + 0.3, y - d + 0.27), color="muted", width=1.2)
            bar(c, x0 + 0.75, yy - 0.13, x0 + 0.75 + k * out, yy + 0.13, tint(LOST, 0.6), color=LOST)
            c.label((x0 + 0.75 + k * out + 0.12, yy), str(lost[i][0]) + r"\text{ " + lost[i][1] + "}", pos="right", gap=0, size=FINE, color=LOST)


@figure("i1-09-lake-that-turned-green", size=(0.95 * FULL, 2.55), kind="drawing",
        alt="A lake seen from above, in a forest. It has two basins with a narrow place between them, and a dashed curtain crosses the narrow "
            "place. The left basin is blue and got nitrogen and carbon. The right basin is bright green and got nitrogen, carbon and phosphorus.")
def lake(c):
    w = 0.95 * FULL
    page(c, w, 2.55)
    rect(c, 0.05, 0.05, 2.54 * w - 0.05, 6.42, fill="#5E7F4F", color=None)
    rng = np.random.default_rng(3)
    mid, y0 = 6.39, 3.45

    def half(x):                                                         # half the width of the lake at x, narrow in the middle
        u = (x - mid) / 5.6
        return 0.0 if abs(u) >= 1 else (0.42 + 2.0 * abs(math.sin(math.pi * u)) ** 1.1 * (1.0 + 0.1 * math.sin(7 * u))) * math.sqrt(1 - u * u) ** 0.6

    def shore(a, b):
        xs = np.linspace(a, b, 60)
        return [(x, y0 + 0.92 * half(x)) for x in xs] + [(x, y0 - half(x)) for x in xs[::-1]]

    for _ in range(420):
        x, y = rng.uniform(0.25, 2.54 * w - 0.25), rng.uniform(0.25, 6.22)
        if all(not (y0 - half(q) - 0.22 < y < y0 + 0.92 * half(q) + 0.22) for q in (x - 0.2, x, x + 0.2)):
            c.circle((x, y), rng.uniform(0.09, 0.16), fill=str(rng.choice(["#3F6238", "#4B7142", "#35552F"])), color=None)
    c.path(shore(mid - 5.6, mid), closed=True, fill="#2F6F9F", color=None)
    c.path(shore(mid, mid + 5.6), closed=True, fill="#8CC63F", color=None)
    c.path(shore(mid - 5.6, mid + 5.6), closed=True, color="#E8DDC0", width=1.4)
    c.segment((mid, y0 - 0.62), (mid, y0 + 0.6), color="#F5C518", width=3.2)
    c.segment((mid, y0 + 0.62), (mid, 5.55), color="white", width=0.9)
    c.rounded_rect(mid - 0.95, 5.5, mid + 0.95, 6.1, 0.1, fill=PAPER, color="muted", width=0.7)
    c.text((mid, 5.8), "curtain", pos="center", gap=0, size="small")
    for x, words in ((mid - 2.9, r"\mathrm{N}+\mathrm{C}"), (mid + 2.9, r"\mathrm{N}+\mathrm{C}+\mathrm{P}")):
        c.rounded_rect(x - 1.15, y0 - 0.38, x + 1.15, y0 + 0.38, 0.1, fill=PAPER, color="muted", width=0.7)
        c.label((x, y0), words, pos="center", gap=0)


@figure("i1-09-phosphate-of-the-world", size=(FULL, 2.8), kind="graph",
        alt="Bars for seven countries. Mined in 2024 in million tonnes of rock: China 110, Morocco 30, United States 20, Russia 14, Jordan 12, "
            "Saudi Arabia 9.5, Viet Nam 2.6. Reserves: China 3,700, Morocco 50,000, United States 1,000, Russia 2,400, Jordan 1,000, Saudi "
            "Arabia 1,000, Viet Nam 30.")
def world(c):
    page(c, FULL, 2.8)
    rows = [r for r in DATA.countries() if r[0] != "World"]
    assert len(rows) == 7
    say_ = {110: "110", 30: "30", 20: "20", 14: "14", 12: "12", 9.5: "9.5", 2.6: "2.6"}
    y0, d = 5.65, 0.82
    c.text((2.85, 6.6), "mined in 2024, million tonnes", pos="right", gap=0, size=FINE)
    c.text((8.0, 6.6), "reserves, million tonnes", pos="right", gap=0, size=FINE)
    for i, (name, made, left) in enumerate(rows):
        y = y0 - d * i
        c.text((2.7, y), name, pos="left", gap=0, size="small")
        bar(c, 2.85, y - 0.24, 2.85 + 3.7 * made / 110, y + 0.24, P)
        bar(c, 8.0, y - 0.24, 8.0 + 3.7 * left / 50000, y + 0.24, "#B08D57")
        c.label((2.85 + 3.7 * made / 110 + 0.12, y), say_[made], pos="right", gap=0, size=FINE)
        n = round(left)
        c.label((8.0 + 3.7 * left / 50000 + 0.12, y), f"{n}" if n < 1000 else f"{n // 1000}{{,}}{n % 1000:03d}", pos="right", gap=0, size=FINE)
    for x in (2.85, 8.0):
        c.segment((x, y0 - 6 * d - 0.4), (x, y0 + 0.4), width=0.9)


YEARS = [(y, left / made) for y, made, left in ROCK]
assert [round(v) for _, v in YEARS] == [87, 130, 101, 369, 305, 288, 318, 327, 308]


@figure("i1-09-years-of-rock", size=(FULL, 2.8), kind="graph",
        alt="Nine points of the reserves divided by the production of a year. 1999: 87, 2004: 130, 2009: 101, 2010: 369, 2014: 305, 2019: 288, "
            "2020: 318, 2022: 327, 2024: 308 years. Between 2009 and 2010 a red arrow marks the jump.")
def years(c):
    page(c, FULL, 2.8)
    f = ph.Frame(c, (1997, 2026), (0, 420), box=(1.3, 0.85, 13.1, 6.3))
    f.axes("", "", "", "", xticks=(2000, 2005, 2010, 2015, 2020, 2025), yticks=(0, 100, 200, 300, 400), over=0.15)
    c.text((0.35, 6.75), "reserves divided by the production of one year, in years", pos="right", gap=0, size=FINE)
    c.arrow(f(2009.5, 135), f(2009.5, 335), color=UP, width=2.4)
    c.text(f(2009.1, 235), "counted again", pos="left", gap=0, size=FINE, color=UP)
    for y, v in YEARS:
        c.circle(f(y, v), 0.12, fill=P, width=0.8)
        low = y in (2009, 2014, 2019)
        c.label(f(y, v), str(round(v)), pos="below" if low else "above", gap=7, size="small", halo=True)


@figure("i1-09-check-years", size=(0.95 * FULL, 2.9), kind="graph",
        alt="Reserves of the world in thousand million tonnes over the years 2000 to 2350. Nine points up to 2024, the last at 74. From there "
            "four invented lines go on: a goes straight down to zero in 2332, b falls faster and faster and is at zero near 2200, c stays level, "
            "d goes up in steps.")
def ahead(c):
    page(c, 0.95 * FULL, 2.9)
    f = ph.Frame(c, (1990, 2360), (0, 110), box=(1.2, 0.95, 12.45, 6.4))
    f.axes("", "", "", "", xticks=(2000, 2100, 2200, 2300), yticks=(0, 25, 50, 75, 100), over=0.2)
    c.text((0.3, 6.95), "reserves, thousand million tonnes", pos="right", gap=0, size=FINE)
    y0, made, left = ROCK[-1]
    end = y0 + left / made
    assert (y0, round(left), round(end)) == (2024, 74000, 2332)
    r = 0.0075                                                           # invented: a use that grows by 0.75 percent a year
    stop = y0 + math.log(1 + r * left / made) / r
    ts = np.linspace(y0, stop, 80)
    c.path(f.pts(ts, [(left - made * (math.exp(r * (t - y0)) - 1) / r) / 1000 for t in ts]), color="#B45309", width=1.8, dash="dashed")
    c.path([f(y0, left / 1000), f(end, 0)], color=MARK, width=1.8)
    c.path([f(y0, left / 1000), f(2350, left / 1000)], color="#2563EB", width=1.8, dash="dotted")
    c.path([f(y0, 74), f(2090, 66), f(2091, 88), f(2180, 76), f(2181, 100), f(2280, 86), f(2281, 104), f(2350, 95)], color=GREEN, width=1.8)
    for at, name, colour in (((2242, 28), "a", MARK), ((2150, 24), "b", "#B45309"), ((2325, 80), "c", "#2563EB"), ((2235, 99), "d", GREEN)):
        c.label(f(*at), name, pos="center", gap=0, color=colour, halo=True)
    for y, _, v in ROCK:
        c.circle(f(y, v / 1000), 0.075, fill=P, width=0.6)

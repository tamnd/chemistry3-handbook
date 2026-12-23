"""I1, Chapter 7, Section 5: the price of aluminium, 1886 on two sides of an ocean, red mud, the mines of the world, the energy of
a kilogram, a scratch that heals, a sapphire, and the Gibbs energy of three oxides against temperature."""

import csv
import itertools
import math
import os

import numpy as np
from _i1_07 import DATA, HERE, MARK, NUMBER, SMALL, ce, page, rect, say
from chb.figlib import FULL, figure, photo, tint
from chb.figlib import physics as ph

COLOURS = "real"
METAL, OXIDE, WOOD, AIR = "#C9CED6", "#E8C9A0", "#B98A5A", "#DCECF6"


@figure("i1-07-price-of-aluminium", size=(FULL, 2.9), kind="graph",
        alt="A graph of the price of aluminium in dollars for one pound from 1850 to 2010 with powers of ten on the upright axis. Three points, 17 dollars in "
            "1850, 9 dollars in 1872 and 8 dollars in 1887, with no data between them, and then a steep fall to 39 cents in 1897. After that "
            "the line stays between 14 cents and 1 dollar 20.")
def price(c):
    page(c, FULL, 2.9)
    f = ph.Frame(c, (1845, 2013), (-1, 1.5), box=(1.5, 1.15, 13.2, 6.75))
    rows = DATA.prices()
    for v, words in ((-1, "0.10"), (0, "1"), (1, "10")):
        c.segment(f(1845, v), f(2013, v), color="light", width=0.5)
        c.label(f(1845, v), words, pos="left", gap=4, size=SMALL)
    for y in range(1850, 2011, 20):
        c.segment(f(y, -1), f(y, -1) - (0, 0.1), width=0.8)
        c.label(f(y, -1), str(y), pos="below", gap=5, size=SMALL)
    c.segment(f(1845, -1), f(2013, -1), width=1.0)
    c.segment(f(1845, -1), f(1845, 1.5), width=1.0)
    c.text((0.15, 7.05), "dollars for one pound", pos="right", gap=0, size=SMALL)
    assert all(-1 < math.log10(p) < 1.5 for _, p in rows)
    years = [y for y, _ in rows]
    holes = [(a, b) for a, b in itertools.pairwise(years) if b - a > 1]
    assert (1872, 1887) in holes, holes
    line = [rows[0]]
    for a, b in itertools.pairwise(rows):
        if b[0] - a[0] > 1:
            c.path([f(y, math.log10(p)) for y, p in line], color=MARK, width=2.0) if len(line) > 1 else None
            line = []
        line.append(b)
    c.path([f(y, math.log10(p)) for y, p in line], color=MARK, width=2.0)
    for y, p in rows:
        if y < 1898:
            c.circle(f(y, math.log10(p)), 0.075, fill=MARK, width=0.4)
    known = dict(rows)
    a, b = f(1872, math.log10(known[1872])), f(1887, math.log10(known[1887]))
    c.text((a + b) / 2, "no data", pos="above", gap=4, size=SMALL, color="muted")
    c.label(b, rf"1887{{:}}\ {say(known[1887], 8)}", pos="right", gap=6, size=SMALL, color=MARK)
    low = f(1897, math.log10(known[1897]))
    c.label(low + (-0.1, -0.05), rf"1897{{:}}\ {say(known[1897], 0.39, 2)}", pos="below left", gap=4, size=SMALL, color=MARK)


@figure("i1-07-hall-and-heroult", size=(FULL, 2.7), kind="story",
        alt="Two drawings side by side. Left, a wooden shed with a slanted roof and a chimney, cut open. A young man stands at a small stove with a pot, a row of "
            "glass jars joined by wires stands on a shelf, and a young woman stands at the door. Right, a hall of brick with two high chimneys, cut "
            "open. A young man stands beside an iron pot, and a machine with a wheel and a belt is joined to the pot by two wires.")
def two_places(c):
    page(c, FULL, 2.7)
    ground = 0.95
    c.segment((0.1, ground), (6.35, ground), color="#6B4F2A", width=2.0)
    c.segment((7.1, ground), (13.35, ground), color="#6B4F2A", width=2.0)
    # the shed
    c.polygon([(0.5, ground), (0.5, 4.2), (5.9, 5.3), (5.9, ground)], fill="#F6EDE0", color=None)
    for i in range(12):
        x = 0.5 + 5.4 * i / 12
        c.segment((x, 3.75 + 1.1 * (x - 0.5) / 5.4), (x, 4.2 + 1.1 * (x - 0.5) / 5.4), color=WOOD, width=1.0)
    c.path([(0.5, ground), (0.5, 4.2)], color=WOOD, width=4)
    c.path([(5.9, 5.3), (5.9, 3.55)], color=WOOD, width=4)
    c.path([(0.15, 4.13), (6.2, 5.36)], color="#7A5230", width=4)
    rect(c, 1.35, 4.42, 1.75, 6.0, fill="#8A929C", width=0.8)
    # stove, pot, jars, wires
    rect(c, 1.05, ground, 2.05, 2.05, fill="#4B5563", width=0.9)
    rect(c, 1.3, 1.2, 1.8, 1.6, fill="#F59E0B", width=0.6)
    c.polygon([(1.22, 2.6), (1.3, 2.05), (1.8, 2.05), (1.88, 2.6)], fill="#374151", width=0.8)
    c.segment((1.45, 2.3), (1.45, 3.15), width=2.0)
    c.segment((1.65, 2.3), (1.65, 3.0), width=2.0)
    rect(c, 2.5, 3.2, 4.4, 3.28, fill=WOOD, color=WOOD)
    for i in range(4):
        x = 2.62 + 0.44 * i
        rect(c, x, 3.28, x + 0.32, 3.72, fill=AIR, width=0.7)
        c.segment((x + 0.09, 3.4), (x + 0.09, 3.85), width=1.2)
        c.segment((x + 0.23, 3.4), (x + 0.23, 3.85), color="#B45309", width=1.2)
        if i:
            c.segment((x - 0.21, 3.85), (x + 0.09, 3.85), width=0.8)
    c.path([(1.45, 3.15), (1.45, 4.05), (2.71, 4.05), (2.71, 3.85)], width=0.8)
    c.path([(1.65, 3.0), (2.2, 3.0), (2.35, 3.05), (4.17, 3.05), (4.17, 3.85)], width=0.8)
    ph.person(c, (2.9, ground), 1.95, arm=170)
    ph.person(c, (5.1, ground), 1.85, arm=-150)
    c.text((3.2, 0.42), "Oberlin, Ohio", pos="center", gap=0, size=SMALL)
    # the works
    c.polygon([(7.6, ground), (7.6, 4.5), (9.0, 5.35), (10.4, 4.5), (11.8, 5.35), (13.1, 4.5), (13.1, ground)], fill="#F6E9E4", color=None)
    c.path([(7.6, ground), (7.6, 4.5), (9.0, 5.35), (10.4, 4.5), (11.8, 5.35), (13.1, 4.5), (13.1, ground)], color="#A3523C", width=3.5)
    for x in (8.0, 12.35):
        rect(c, x, 4.75, x + 0.42, 6.6, fill="#C06A50", width=0.8)
    c.circle((8.65, 2.05), 0.75, fill=METAL, width=1.0)
    c.circle((8.65, 2.05), 0.14, fill="ink")
    rect(c, 8.1, ground, 9.2, 1.3, fill="#4B5563", width=0.8)
    c.circle((10.0, 1.65), 0.34, fill="#B45309", width=1.0)
    rect(c, 9.6, ground, 10.4, 1.3, fill="#4B5563", width=0.8)
    c.segment((8.65, 2.8), (10.0, 1.99), width=1.0)
    c.segment((8.65, 1.3), (10.0, 1.31), width=1.0)
    c.polygon([(11.0, 2.0), (11.1, ground), (12.0, ground), (12.1, 2.0)], fill="#374151", width=0.8)
    rect(c, 11.4, 1.6, 11.7, 3.0, fill="#1F2937", width=0.6)
    c.path([(10.34, 1.65), (10.7, 1.65), (11.05, 1.5)], width=0.9)
    c.path([(10.0, 1.99), (10.0, 3.35), (11.55, 3.35), (11.55, 3.0)], width=0.9)
    ph.person(c, (12.6, ground), 1.95, arm=150)
    c.text((10.2, 0.42), "France", pos="center", gap=0, size=SMALL)


@figure("i1-07-red-mud", size=(FULL, 1.8), kind="photograph",
        alt="A view from space of fields, woods and small towns under a few white clouds. A bright red band begins at a red basin right of the middle and runs along a "
            "valley to the left through two towns.")
def mud(c):
    photo.show(c, photo.read("photos/red-mud"), 2.54 * FULL - 0.1, bar=False, credit=False)


PLACE = {"Guinea": (-11, 11), "Australia": (134, -24), "China": (108, 33), "Brazil": (-53, -8), "Indonesia": (112, -1), "India": (79, 21), "Russia": (62, 58),
         "Jamaica": (-77, 18), "Saudi Arabia": (44, 25), "Kazakhstan": (67, 48), "Vietnam": (107.5, 12), "Turkey": (34, 39), "Greece": (22, 38.5)}
NAMED = {"Guinea": "center", "Australia": "center", "China": "center", "Brazil": "center", "Indonesia": "left", "India": "below", "Vietnam": "right", "Jamaica": "above"}


@figure("i1-07-bauxite-of-the-world", size=(FULL, 2.75), kind="map",
        alt="A map of the world with a circle on each country that mines bauxite, its area as large as the amount. The largest circles lie on Guinea, 130, Australia, "
            "100, and China, 93. Middle circles lie on Brazil, 33, Indonesia, 32, and India, 25. Small ones lie on Jamaica, 6, Vietnam, 4, and seven more.")
def world(c):
    page(c, FULL, 2.75)
    rings = {}
    with open(os.path.join(HERE, "..", "..", "data/F4/land-outline/extract/land.csv"), newline="", encoding="utf-8") as h:
        for r in csv.DictReader(h):
            rings.setdefault(r["ring"], []).append((float(r["lon"]), float(r["lat"])))
    k = 13.3 / 330
    at = lambda lon, lat: np.array((0.05 + k * (lon + 135), 2.0 + 1.12 * k * (lat + 22)))
    low = at(0, -47)[1]
    for ring in rings.values():
        pts = [at(*p) for p in ring]
        pts = [np.array((min(max(p[0], 0.05), 13.4), min(max(p[1], low), 6.9))) for p in pts]
        if max(p[0] for p in pts) - min(p[0] for p in pts) > 0.1 and max(p[1] for p in pts) - min(p[1] for p in pts) > 0.05:
            c.polygon(pts, fill="#E6E8EB", color="#C3C8CE", width=0.4)
    mined = {n: m for n, m, _ in DATA.mines()}
    assert set(PLACE) <= set(mined), sorted(mined)
    assert abs(sum(m for n, m in mined.items() if n != "world") - 450) < 5
    size = lambda m: 0.092 * math.sqrt(m)
    for name, p in sorted(PLACE.items(), key=lambda t: -mined[t[0]]):
        q, r = at(*p), size(mined[name])
        c.circle(q, r, fill="#C2513A", color="white", width=0.6)
        if name in NAMED:
            v = mined[name]
            number = f"{v:.0f}"
            if NAMED[name] == "center":
                c.text(q + (0, 0.16), name, pos="center", gap=0, size=SMALL, color="white")
                c.label(q - (0, 0.22), number, pos="center", gap=0, size=SMALL, color="white")
            else:
                spot = {"above": (0, r), "below": (0, -r), "right": (r, 0), "left": (-0.75 * r, -0.62 * r)}[NAMED[name]]
                c.text(q + spot, f"{name} {number}", pos=NAMED[name], gap=2, size=SMALL)


@figure("i1-07-energy-of-a-can", size=(0.95 * FULL, 1.75), kind="graph",
        alt="Three bars for one kilogram of aluminium in kilowatt hours. The least from the oxide 5.1, a common cell 14.4, and the least to melt an old can 0.39.")
def can(c):
    w = 0.95 * FULL
    page(c, w, 1.75)
    k, x0 = 7.3 / 14.4, 4.4
    rows = (("oxide, the least", NUMBER["least with carbon, kWh/kg"], "5.1", 1, tint(MARK, 0.45)),
            ("oxide, in a cell", 14.4, "14.4", 1, MARK), ("old can, melted", 0.39, "0.39", 2, "#B45309"))
    for i, (words, v, printed, digits, colour) in enumerate(rows):
        y = 3.55 - 1.25 * i
        c.text((x0 - 0.2, y), words, pos="left", gap=0)
        rect(c, x0, y - 0.36, x0 + k * v, y + 0.36, fill=colour, width=0.6)
        c.label((x0 + k * v, y), say(v, float(printed), digits), pos="right", gap=5)
    c.segment((x0, 0.45), (x0, 4.15), width=1.0)
    c.text((x0 + 7.3, 0.35), "kWh for one kilogram", pos="left", gap=0, size=SMALL, color="muted")


@figure("i1-07-strong-oxide-weak-metal", size=(FULL, 2.0), kind="story",
        alt="Three cuts through the surface of aluminium, joined by arrows. First a grey metal with a sand-coloured skin on top. Then a notch goes through the skin into "
            "the metal, and molecules of oxygen come to the bare place. Last the skin covers the notch too.")
def scratch(c):
    page(c, FULL, 2.0)
    wide, low, top, skin = 3.7, 0.95, 2.7, 0.22
    for n, words in enumerate(("before", "right after", "a moment later")):
        x0 = 0.15 + n * 4.72
        notch = [(x0, top), (x0 + 1.3, top), (x0 + 1.85, top - 0.95), (x0 + 2.4, top), (x0 + wide, top)] if n else [(x0, top), (x0 + wide, top)]
        c.polygon([(x0, low), *notch, (x0 + wide, low)], fill=METAL, color=None)
        up = lambda pts: [(x, y + skin) for x, y in pts]
        if n == 1:
            for part in (notch[:2], notch[3:]):
                c.polygon([*part, *reversed(up(part))], fill=OXIDE, color="#8A6A3A", width=0.7)
            for x, y, a in ((1.55, 3.3, 30), (2.2, 3.7, -40), (1.85, 2.65, 80)):
                u = 0.13 * np.array((math.cos(math.radians(a)), math.sin(math.radians(a))))
                for s in (-1, 1):
                    c.circle(np.array((x0 + x, y)) + s * u, 0.15, fill="#D1321F", width=0.5)
        elif n == 2:
            inner = [(x0, top), (x0 + 1.3, top), (x0 + 1.85, top - 0.95), (x0 + 2.4, top), (x0 + wide, top)]
            outer = [(x0, top + skin), (x0 + 1.42, top + skin), (x0 + 1.85, top - 0.52), (x0 + 2.28, top + skin), (x0 + wide, top + skin)]
            c.polygon([*inner, *reversed(outer)], fill=OXIDE, color="#8A6A3A", width=0.7)
        else:
            c.polygon([*notch, *reversed(up(notch))], fill=OXIDE, color="#8A6A3A", width=0.7)
        c.label((x0 + 0.5, low + 0.45), ce("Al"), pos="center", gap=0)
        if n < 2:
            c.arrow((x0 + wide + 0.15, 1.9), (x0 + wide + 0.87, 1.9), width=1.6)
        c.text((x0 + wide / 2, 0.42), words, pos="center", gap=0, size=SMALL)
    c.label((2.0, top + skin), ce("Al2O3"), pos="above", gap=3, color="#8A6A3A")


@figure("i1-07-sapphire-ruby", size=(0.8 * FULL, 2.34), kind="photograph",
        alt="A rough blue crystal with a flat upper edge, narrow at the lower end, on a white ground. Fine straight lines cross its face, and yellow-brown rock "
            "sticks to the left and lower side.")
def sapphire(c):
    photo.show(c, photo.read("photos/sapphire-ruby"), 2.54 * 0.8 * FULL - 0.1, bar=False, credit=False)


def nbs():
    out = {}
    with open(os.path.join(HERE, "..", "..", "data/P2/nbs-270/extract/values.csv"), newline="", encoding="utf-8") as h:
        for r in csv.DictReader(h):
            if r["dfH_kcal"] and r["S_cal"] and r["species"] not in out:
                out[r["species"]] = (4.184 * float(r["dfH_kcal"]), 4.184 * float(r["S_cal"]))
    return out


@figure("i1-07-check-why-not-carbon-only", size=(0.85 * FULL, 3.3), kind="graph",
        alt="A graph of Gibbs energy for one mole of oxygen against the temperature from 0 to 2200 degrees. Three lines rise: iron oxide on top, zinc oxide in the middle, "
            "aluminium oxide far below. The line of carbon monoxide falls and crosses the line of iron oxide near 640, that of zinc oxide near 980 and "
            "that of aluminium oxide near 2040 degrees.")
def ellingham(c):
    w = 0.85 * FULL
    page(c, w, 3.3)
    v = nbs()
    f = ph.Frame(c, (0, 2200), (-1100, 0), box=(1.75, 1.3, 11.1, 7.6))
    for y in range(-1000, 1, 200):
        c.segment(f(0, y), f(2200, y), color="light", width=0.5)
        c.label(f(0, y), str(y), pos="left", gap=4, size=SMALL)
    for x in range(0, 2001, 500):
        c.segment(f(x, -1100), f(x, -1100) - (0, 0.1), width=0.8)
        c.label(f(x, -1100), str(x), pos="below", gap=5, size=SMALL)
    c.segment(f(0, -1100), f(2200, -1100), width=1.0)
    c.segment(f(0, -1100), f(0, 0), width=1.0)
    o = v["O2(g)"][1]
    lines = {}
    for name, m, metal, n, per in (("ZnO(cr)", 1, "Zn(cr)", 1, 2.0), ("Fe2O3(cr)", 2, "Fe(cr)", 3, 2 / 3), ("Al2O3(cr)", 2, "Al(cr)", 3, 2 / 3), ("CO(g)", 1, r"C(cr, \text{graphite})", 1, 2.0)):
        h = per * v[name][0]
        s = per * (v[name][1] - m * v[metal][1]) - o
        lines[name] = lambda t, h=h, s=s: h - (t + 273.15) * s / 1000
    carbon, cuts = lines["CO(g)"], []
    for name, colour, words, cut in (("Fe2O3(cr)", "#A3523C", "Fe2O3", 640), ("ZnO(cr)", "#6B7280", "ZnO", 980), ("Al2O3(cr)", "#1D4ED8", "Al2O3", 2040)):
        g = lines[name]
        c.segment(f(0, g(0)), f(2200, g(2200)), color=colour, width=2.0)
        slope = (g(1000) - g(0) - carbon(1000) + carbon(0)) / 1000
        meet = (carbon(0) - g(0)) / slope
        assert abs(meet - cut) < 12, (name, meet)
        cuts.append(f(meet, g(meet)))
        c.label(f(330, g(330)), ce(words), pos="above", gap=4, color=colour)
    c.segment(f(0, carbon(0)), f(2200, carbon(2200)), color="ink", width=2.4)
    for p in cuts:
        c.circle(p, 0.1, fill="white", width=1.0)
    c.label(f(1420, carbon(1420)), ce("CO"), pos="below left", gap=4)
    c.text((0.1, 7.95), "kJ for one mole of oxygen", pos="right", gap=0, size=SMALL)
    c.text((11.1, 0.35), "temperature, °C", pos="left", gap=0, size=SMALL)

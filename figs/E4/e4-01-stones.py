"""E4, Chapter 1: the figures of the sections on meteorites and on the two tables."""

import csv
import random
from pathlib import Path

from _e4_01 import (
    AIR,
    BACK,
    CRUST,
    FILL,
    GREY,
    IRON,
    LINE,
    MARK,
    MELT,
    PALE,
    ROCK,
    SULFUR,
    WRONG,
    blob,
    card,
    dot,
    lead,
    left,
    math,
    page,
    rect,
    says,
    tint,
    words,
)
from chb.figlib import FULL, figure

DATA = Path(__file__).resolve().parents[2] / "data" / "E4" / "crust-and-chondrite" / "extract"


def rows(name):
    with open(DATA / name, encoding="utf-8") as f:
        return list(csv.DictReader(f))


def drops(c, x, y, rx, ry, seed, rmin, rmax, metal, tries, edge=1.2):
    """The cut face of a chondrite in an oval: round drops, broken drops, grains of metal, dust. The places are chosen by chance."""
    rng = random.Random(seed)
    c.polygon(blob(x, y, rx, ry, rng, 0.035), fill="#8F897E", color="#4B463E", width=edge, layer=BACK)
    placed = []

    def free(px, py, r, gap):
        far = math.hypot((px - x) / (rx - r - gap - 0.05 * rx), (py - y) / (ry - r - gap - 0.05 * ry))
        return far < 0.95 and all(math.hypot(px - a, py - b) > r + s + gap for a, b, s in placed)

    colours = ("#D9D2C2", "#BDB49F", "#C9BFA8", "#AFA79A", "#E3DDD0")
    for _ in range(tries):
        r = rmin + (rmax - rmin) * rng.random() ** 2.2
        px, py = x + rng.uniform(-rx, rx), y + rng.uniform(-ry, ry)
        if not free(px, py, r, 0.02 * rx):
            continue
        placed.append((px, py, r))
        colour = rng.choice(colours)
        if rng.random() < 0.2:
            a = rng.uniform(0, 360)
            pts = [(px + r * math.cos(math.radians(a + t)), py + r * math.sin(math.radians(a + t))) for t in range(0, 215, 8)]
            c.polygon(pts, fill=colour, color="#5B554B", width=0.6, layer=FILL)
            continue
        c.circle((px, py), r, fill=colour, color="#5B554B", width=0.6, layer=FILL)
        if r > 0.55 * rmax:
            t = rng.uniform(0, math.pi)
            for d in (-0.5, -0.17, 0.17, 0.5):
                h = 0.72 * math.sqrt(1 - d * d) * r
                mx, my = px - d * r * math.sin(t), py + d * r * math.cos(t)
                c.segment((mx - h * math.cos(t), my - h * math.sin(t)), (mx + h * math.cos(t), my + h * math.sin(t)), color="#8A8272", width=0.8)
    done = 0
    for _ in range(4000):
        r = rng.uniform(0.45, 1.0) * rmin
        px, py = x + rng.uniform(-rx, rx), y + rng.uniform(-ry, ry)
        if done < metal and free(px, py, r, 0.0):
            placed.append((px, py, r))
            done += 1
            c.polygon(blob(px, py, r * 1.2, r * 0.8, rng, 0.25, 14), fill="#F2F4F7", color="#6B7280", width=0.5, layer=FILL)
    assert done == metal
    return placed


@figure("e4-01-a-stone-with-drops", size=(FULL, 2.9), aspect="auto", kind="drawing",
        alt="The dark grey cut face of a stone. In it lie many round pale drops of different sizes, some with stripes and some broken in half, and small bright grains of metal. Labels name a round drop, a broken drop, a grain of metal and the fine dust between them.")
def stone_with_drops(c):
    """E4, Chapter 1, fig:wtc-stone-with-drops."""
    page(c, FULL, 2.9)
    drops(c, 5.0, 3.85, 4.4, 3.1, 11, 0.12, 0.62, 40, 5200, 1.6)
    for y, t, p in ((5.9, "a grain of metal", (8.85, 4.68)), (4.5, "a broken drop", (6.35, 3.6)), (3.1, "a round drop", (7.35, 2.75)), (1.7, "fine dust", (8.4, 2.2))):
        lead(c, (10.05, y), p)
        left(c, 10.15, y, t)
    says(c, 13.35, 0.3, "drawn by chance, not a photograph")


def lava(c, x, y, rx, ry, seed):
    rng = random.Random(seed)
    c.polygon(blob(x, y, rx, ry, rng, 0.05), fill="#4A4A4F", color="#26262A", width=1.2, layer=BACK)
    for _ in range(70):
        t, d = rng.uniform(0, 2 * math.pi), 0.82 * math.sqrt(rng.random())
        px, py, a, h = x + d * rx * math.cos(t), y + d * ry * math.sin(t), rng.uniform(0, math.pi), rng.uniform(0.05, 0.11) * rx
        c.segment((px - h * math.cos(a), py - h * math.sin(a)), (px + h * math.cos(a), py + h * math.sin(a)), color=rng.choice(("#8B8B92", "#6E7F6E", "#A5A5AB")), width=1.3, layer=FILL)


def metal(c, x, y, rx, ry, seed):
    rng = random.Random(seed)
    c.polygon(blob(x, y, rx, ry, rng, 0.05), fill="#C9CCD2", color="#4B5563", width=1.2, layer=BACK)
    for t in (0.12, 0.12 + math.pi / 3, 0.12 + 2 * math.pi / 3):
        for d in (-0.55, -0.2, 0.15, 0.5):
            h = 0.8 * math.sqrt(1 - d * d) * min(rx, ry)
            px, py = x - d * rx * math.sin(t), y + d * ry * math.cos(t)
            c.segment((px - h * math.cos(t), py - h * math.sin(t)), (px + h * math.cos(t), py + h * math.sin(t)), color=rng.choice(("#8D939E", "#EEF0F3")), width=2.0, layer=FILL)


def body(c, x, y, kind):
    """A small cut body: mixed all through, or sorted into metal and stone, with the part in question marked."""
    r = 0.62
    if kind == "mixed":
        c.circle((x, y), r, fill=tint(ROCK, 0.7), color=ROCK, width=1.0, layer=BACK)
        rng = random.Random(3)
        for _ in range(26):
            t, d = rng.uniform(0, 2 * math.pi), 0.86 * r * math.sqrt(rng.random())
            c.circle((x + d * math.cos(t), y + d * math.sin(t)), 0.045, fill=IRON, color=IRON, width=0.3, layer=FILL)
        return
    c.circle((x, y), r, fill=tint(ROCK, 0.7 if kind == "core" else 0.35), color=ROCK, width=1.0, layer=BACK)
    c.circle((x, y), 0.5 * r, fill=tint(IRON, 0.25 if kind == "core" else 0.75), color=IRON, width=1.0, layer=FILL)


@figure("e4-01-three-families", size=(FULL, 3.0), aspect="auto", kind="drawing",
        alt="Three columns. Iron: metal with crossed bands, mostly iron and nickel, a sample of the core of a broken body. Stone with drops: round drops and bright grains, never melted as a whole, a sample of the building material. Stone without drops: dark with fine crystals and no metal, a sample of the outer part of a melted body.")
def families(c):
    """E4, Chapter 1, fig:wtc-three-families."""
    page(c, FULL, 3.0)
    for x, head, draw in ((2.25, "iron", "core"), (6.75, "stone with drops", "mixed"), (11.25, "stone without drops", "stone")):
        card(c, x - 2.12, 0.15, x + 2.12, 7.45, head, colour=IRON if draw == "core" else ROCK if draw == "mixed" else GREY)
        if draw == "core":
            metal(c, x, 5.55, 1.45, 1.05, 2)
        elif draw == "mixed":
            drops(c, x, 5.55, 1.5, 1.05, 5, 0.07, 0.28, 12, 1500)
        else:
            lava(c, x, 5.55, 1.45, 1.05, 8)
        body(c, x, 2.05, draw)
    for x, what, sample in ((2.25, ["metal with", "crossed bands"], "of a core"), (6.75, ["drops and metal,", "never sorted"], "of the flour"),
                            (11.25, ["once a lava,", "no metal left"], "of a crust")):
        words(c, x, 3.7, what)
        words(c, x, 0.95, "a sample")
        words(c, x, 0.53, sample)


@figure("e4-01-sun-against-chondrite", size=(FULL, 3.6), aspect="auto", kind="graph",
        alt="A map with powers of ten on both axes: atoms in the Sun and in the CI chondrite, for a million atoms of silicon. Most points lie on the line of equal shares, from gold at 0.2 to magnesium and iron at about a million. Oxygen, carbon and nitrogen lie a little below the line, hydrogen, neon, argon and helium far below, and lithium lies above.")
def sun(c):
    """E4, Chapter 1, fig:wtc-sun-and-chondrite."""
    page(c, FULL, 3.6)
    x0, y0, x1, y1 = 1.5, 1.35, 10.9, 8.2
    lo, hi, low, high = -1.2, 10.8, -3.2, 8.2

    def at(u, v):
        return x0 + (x1 - x0) * (u - lo) / (hi - lo), y0 + (y1 - y0) * (v - low) / (high - low)

    for p in range(0, 11, 2):
        x = at(p, low)[0]
        c.segment((x, y0), (x, y1), color="light", width=0.7, layer=BACK)
        words(c, x, y0 - 0.32, "1" if p == 0 else f"$10^{{{p}}}$")
    for p in range(-2, 9, 2):
        y = at(lo, p)[1]
        c.segment((x0, y), (x1, y), color="light", width=0.7, layer=BACK)
        words(c, x0 - 0.1, y, "1" if p == 0 else f"$10^{{{p}}}$", pos="left", gap=1.5)
    c.path([(x0, y0), (x1 + 0.3, y0)], arrow="->", width=1.0)
    c.path([(x0, y0), (x0, y1 + 0.3)], arrow="->", width=1.0)
    words(c, (x0 + x1) / 2, y0 - 0.85, "atoms in the Sun, for a million of silicon", colour="mutedtext")
    left(c, 0.1, y1 + 0.55, "atoms in the CI chondrite", colour="mutedtext")
    c.segment(at(lo, lo), at(high, high), color=GREY, width=1.2)
    words(c, *at(2.0, 3.75), "the same", colour="mutedtext")
    place = {"H": (0, -0.32), "He": (0, 0.32), "C": (0.3, -0.12), "N": (0.3, -0.12), "O": (0.32, 0.05), "Ne": (0, 0.32), "Ar": (0, 0.32), "Li": (0, 0.32), "Au": (0.32, -0.1),
             "Ag": (-0.02, 0.27), "Mg": (-0.35, 0.18), "S": (0.28, -0.15), "Ni": (0.32, -0.16), "Sr": (0.3, -0.15), "Cu": (0.33, -0.15), "Ti": (0.27, -0.2)}
    gas = {"H", "He", "C", "N", "O", "Ne", "Ar"}
    for r in rows("crust-and-chondrite.csv"):
        if not r["a_sun"]:
            continue
        s = r["symbol"]
        x, y = at(float(r["a_sun"]) - 7.56 + 6, float(r["a_chondrite"]) - 7.55 + 6)
        colour = AIR if s in gas else WRONG if s == "Li" else ROCK
        dot(c, x, y, colour, 0.075)
        if s in place:
            words(c, x + place[s][0], y + place[s][1], s, colour=colour)
    left(c, 11.35, 7.6, ["on the line:", "all that is", "no gas"], colour=ROCK)
    left(c, 11.35, 5.2, ["below it:", "gases that a", "stone lost"], colour=AIR)
    left(c, 11.35, 2.9, ["above it: Li,", "which the Sun", "has burned"], colour=WRONG)
    says(c, 13.35, 0.2, "measured")


@figure("e4-01-check-which-one-was-melted", size=(FULL, 2.6), aspect="auto", kind="drawing",
        alt="A table with three invented meteorites. A: metal with bands, 92 percent iron and 7.5 percent nickel. B: stone with round drops and grains of metal, 1.7 percent nickel. C: dark stone without drops and without metal, 0.002 percent nickel.")
def check_melted(c):
    """E4, Chapter 1, fig:wtc-check-melted."""
    page(c, FULL, 2.6)
    for x, name in ((4.0, "A"), (7.9, "B"), (11.8, "C")):
        words(c, x, 6.25, name)
    metal(c, 4.0, 4.75, 1.2, 0.9, 6)
    drops(c, 7.9, 4.75, 1.3, 0.95, 21, 0.07, 0.25, 10, 1300)
    lava(c, 11.8, 4.75, 1.25, 0.9, 13)
    for y, head, cells in ((3.1, "you see", ("bands, only metal", "drops and metal", "no drops, no metal")), (2.3, "nickel", (r"7.5 \%", r"1.7 \%", r"0.002 \%")),
                           (1.5, "iron", (r"92 \%", r"27 \%", r"14 \%"))):
        left(c, 0.1, y, head)
        for x, t in zip((4.0, 7.9, 11.8), cells, strict=True):
            words(c, x, y, t)
        c.segment((0.1, y + 0.42), (13.35, y + 0.42), color=PALE, width=0.8)
    says(c, 13.35, 0.5, "invented")


EIGHT = ("O", "Si", "Al", "Fe", "Ca", "Na", "Mg", "K")
MASS = {"O": 15.999, "Si": 28.085, "Al": 26.982, "Fe": 55.845, "Ca": 40.078, "Na": 22.990, "Mg": 24.305, "K": 39.098, "Ti": 47.867}


@figure("e4-01-crust-in-eight-elements", size=(FULL, 2.9), aspect="auto", kind="graph",
        alt="Pairs of bars for the eight common elements of the crust. By mass: oxygen 46.4, silicon 28.2, aluminium 8.2, iron 5.6, calcium 4.2, sodium 2.4, magnesium 2.3, potassium 2.1 percent. By atoms: oxygen 62.0, silicon 21.4, aluminium 6.5, and iron, calcium, sodium and magnesium about 2 each, potassium 1.1.")
def eight(c):
    """E4, Chapter 1, fig:wtc-eight."""
    page(c, FULL, 2.9)
    mass = {r["symbol"]: float(r["crust_ppm"]) / 1e4 for r in rows("crust-and-chondrite.csv") if r["crust_ppm"]}
    mol = {s: mass[s] / m for s, m in MASS.items()}
    atoms = {s: 100 * mol[s] / sum(mol.values()) for s in mol}
    assert abs(atoms["O"] - 62.0) < 0.05 and abs(atoms["Fe"] - 2.16) < 0.01
    y0, unit = 1.0, 4.9 / 65
    for v in (0, 20, 40, 60):
        c.segment((1.1, y0 + v * unit), (13.2, y0 + v * unit), color="light", width=0.7, layer=BACK)
        words(c, 1.0, y0 + v * unit, str(v), pos="left", gap=1.5)
    left(c, 0.1, y0 + 65 * unit + 0.75, "percent of the crust", colour="mutedtext")
    for i, s in enumerate(EIGHT):
        x = 1.95 + i * 1.52
        for dx, v, colour in ((-0.33, mass[s], CRUST), (0.33, atoms[s], AIR)):
            rect(c, x + dx - 0.3, y0, x + dx + 0.3, y0 + v * unit, colour=colour, width=0.9, fill=tint(colour, 0.5), layer=FILL)
            words(c, x + dx, y0 + v * unit + 0.24, f"{v + 1e-9:.1f}")
        words(c, x, 0.62, s)
    for y, colour, t in ((5.0, CRUST, "by mass"), (4.45, AIR, "by atoms")):
        rect(c, 9.6, y - 0.16, 10.0, y + 0.16, colour=colour, width=0.9, fill=tint(colour, 0.5), layer=FILL)
        left(c, 10.15, y, t)
    c.segment((1.1, y0), (13.2, y0), width=1.0)


@figure("e4-01-one-in-a-million", size=(FULL, 3.0), aspect="auto", kind="drawing",
        alt="Left, a large square sheet that stands for a thousand by a thousand small squares, with a tiny mark in it. Right, a corner of the sheet with 30 by 30 small squares, much larger: 75 of them are filled for the nickel of the crust, and one square with a yellow edge stands for the gold, which needs only a 250th of it.")
def ppm(c):
    """E4, Chapter 1, fig:wtc-ppm."""
    page(c, FULL, 3.0)
    a, side = 0.5, 5.9
    rect(c, a, 0.95, a + side, 0.95 + side, colour=LINE, fill=tint(CRUST, 0.86), layer=BACK)
    small = side * 30 / 1000
    ux, uy = 3.6, 3.3
    rect(c, ux, uy, ux + small, uy + small, colour=WRONG, width=1.1, fill="#ffffff", layer=MARK)
    bx, big = 7.75, 5.4
    by = 1.2
    rect(c, bx, by, bx + big, by + big, colour=WRONG, width=1.2, fill=tint(CRUST, 0.86), layer=BACK)
    for u, v in (((ux + small, uy + small), (bx, by + big)), ((ux + small, uy), (bx, by))):
        c.segment(u, v, color=GREY, width=0.7, dash="dashed")
    d = big / 30
    for i in range(1, 30):
        c.segment((bx + i * d, by), (bx + i * d, by + big), color=tint(CRUST, 0.6), width=0.35, layer=BACK)
        c.segment((bx, by + i * d), (bx + big, by + i * d), color=tint(CRUST, 0.6), width=0.35, layer=BACK)
    n = 0
    for j in range(5):
        for i in range(15):
            rect(c, bx + (4 + i) * d, by + (17 + j) * d, bx + (5 + i) * d, by + (18 + j) * d, colour="#ffffff", width=0.3, fill=IRON, layer=FILL)
            n += 1
    assert n == 75
    rect(c, bx + 10 * d, by + 7 * d, bx + 11 * d, by + 8 * d, colour=SULFUR, width=1.6, layer=MARK)
    words(c, bx + big / 2, by + 24.5 * d, "nickel: 75 squares", colour=IRON)
    words(c, bx + big / 2, by + 11.0 * d, "gold: a 250th of one square", colour=SULFUR)
    lead(c, (bx + 10.5 * d, by + 9.6 * d), (bx + 10.5 * d, by + 8.1 * d))
    words(c, a + side / 2, 7.2, "a sheet of 1000 by 1000")
    words(c, a + side / 2, 0.5, "a million squares, all the crust")
    words(c, bx + big / 2, 7.2, "a piece of 30 by 30")


@figure("e4-01-two-columns-one-crust", size=(FULL, 2.9), aspect="auto", kind="graph",
        alt="Two rows of five dots over the years, with powers of ten upwards. Tin: Goldschmidt 1937 40, Rankama 1954 40, Mason 1958 3, Vinogradov 1962 2.5, Taylor 1964 2 ppm. Tungsten: 69, then 1.5, 1, 1.3 and 1.5 ppm.")
def columns(c):
    """E4, Chapter 1, fig:wtc-two-columns."""
    page(c, FULL, 2.9)
    x0, x1, y0, y1 = 1.4, 13.0, 1.55, 6.2
    xs = [2.6 + 2.35 * i for i in range(5)]

    def up(v):
        return y0 + (y1 - y0) * (math.log10(v) + 0.45) / 2.5

    for v in (1, 10, 100):
        c.segment((x0, up(v)), (x1, up(v)), color="light", width=0.7, layer=BACK)
        words(c, x0 - 0.1, up(v), str(v), pos="left", gap=1.5)
    for k in range(2, 10):
        for p in (1, 10):
            c.segment((x0 - 0.06, up(k * p)), (x0, up(k * p)), width=0.6)
    c.path([(x0, y0), (x0, y1 + 0.3)], arrow="->", width=1.0)
    c.segment((x0, y0), (x1, y0), width=1.0)
    left(c, 0.1, y1 + 0.7, "ppm in the crust", colour="mutedtext")
    table = {r["element"]: r for r in rows("five-authors.csv")}
    keys = ("goldschmidt_1937", "rankama_1954", "mason_1958", "vinogradov_1962", "taylor_1964")
    for el, colour in (("tin", IRON), ("tungsten", MELT)):
        vals = [float(table[el][k]) for k in keys]
        c.path([(x, up(v)) for x, v in zip(xs, vals, strict=True)], color=tint(colour, 0.4), width=1.2, dash="dashed")
        for x, v in zip(xs, vals, strict=True):
            dot(c, x, up(v), colour, 0.1)
            words(c, x, up(v) + (0.36 if (el == "tin") != (x == xs[0]) else -0.36), f"{v:g}", colour=colour)
    left(c, 5.6, up(40), "tin", colour=IRON)
    words(c, 3.15, up(5), "tungsten", colour=MELT)
    for x, k in zip(xs, keys, strict=True):
        name, year = k.split("_")
        words(c, x, y0 - 0.38, name.capitalize())
        words(c, x, y0 - 0.8, year, colour="mutedtext")
    says(c, 13.35, 0.25, "measured or taken over by the authors")


@figure("e4-01-check-percent-of-what", size=(FULL, 1.75), aspect="auto", kind="drawing",
        alt="Four cards with sentences. 1: The aluminium is 8.23 percent. 2: There are 75 ppm of nickel. 3: The core holds 87 percent. 4: Oxygen is 62 percent of the crust.")
def check_of_what(c):
    """E4, Chapter 1, fig:wtc-check-of-what."""
    page(c, FULL, 1.75)
    for x, y, n, t in ((0.1, 2.35, 1, r"The aluminium is 8.23 \%."), (6.85, 2.35, 2, "There are 75 ppm of nickel."),
                       (0.1, 0.35, 3, r"The core holds 87 \%."), (6.85, 0.35, 4, r"Oxygen is 62 \% of the crust.")):
        card(c, x, y, x + 6.5, y + 1.65, colour=AIR)
        c.circle((x + 0.6, y + 0.82), 0.3, fill="#ffffff", color=AIR, width=1.2)
        words(c, x + 0.6, y + 0.82, str(n), colour=AIR)
        left(c, x + 1.15, y + 0.82, t)


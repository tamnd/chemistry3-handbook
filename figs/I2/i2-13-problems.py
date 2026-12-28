"""I2, Chapter 13: three labels, the pictures of the problems and of one answer, and the five passports. fig:wrk-labels, fig:wrk-three-drawings,
fig:wrk-two-inks, fig:wrk-blood, fig:wrk-every-metal, fig:wrk-lost-on-the-way, fig:wrk-summary."""

import math
import random

from _i2 import STRUT, page, shelves
from _i2_10 import METALS, Frame
from _i2_13 import PHOTON
from _i2_13_draw import CHAIN, EDGE, FIBRE, INK, IRON2, IRON3, OXYGEN, PAPER, SEA, WATER_HUE, curl, disc, water

from chb.figlib import FULL, boxes, figure, tint


@figure("i2-13-three-labels", size=(FULL, 3.1), aspect="auto", kind="drawing",
        alt="Three drawn packages without a brand: a jar of black olives, a bottle of shampoo, a can. Under each stand the words to look for: iron gluconate, E 579; EDTA, "
            "etidronate; calcium disodium EDTA, E 385, citrate, E 330.")
def labels(c):
    page(c, FULL, 3.1)
    top = 7.6
    # olives
    x = 2.35
    c.rounded_rect(x - 0.95, 4.2, x + 0.95, 6.85, 0.25, fill="#EAF1F4", color=EDGE, width=1.4)
    c.rounded_rect(x - 0.8, 6.85, x + 0.8, 7.3, 0.08, fill="#94A3B8", color=EDGE, width=1.4)
    for u, v in ((-0.6, 6.4), (0.0, 6.45), (0.6, 6.4), (-0.6, 4.55), (0.0, 4.5), (0.6, 4.55)):
        c.circle((x + u, v), 0.24, fill="#2B2530", color="#111827", width=0.8)
    c.polygon([(x - 0.95, 4.95), (x + 0.95, 4.95), (x + 0.95, 6.0), (x - 0.95, 6.0)], fill="white", color=EDGE, width=1.0)
    c.text((x, 5.47), STRUT + "olives", gap=0)
    # shampoo
    x = 6.75
    c.rounded_rect(x - 0.85, 4.2, x + 0.85, 6.7, 0.3, fill="#CFE6DF", color=EDGE, width=1.4)
    c.rounded_rect(x - 0.35, 6.7, x + 0.35, 7.3, 0.06, fill="#0F6868", color=EDGE, width=1.4)
    c.polygon([(x - 0.85, 4.95), (x + 0.85, 4.95), (x + 0.85, 6.0), (x - 0.85, 6.0)], fill="white", color=EDGE, width=1.0)
    c.text((x, 5.47), STRUT + "shampoo", gap=0)
    # a can
    x = 11.15
    c.polygon([(x - 1.05, 4.3), (x + 1.05, 4.3), (x + 1.05, 6.8), (x - 1.05, 6.8)], fill="#E5E7EB", color=EDGE, width=1.4)
    for y in (4.3, 6.8):
        c.rounded_rect(x - 1.12, y - 0.12, x + 1.12, y + 0.12, 0.05, fill="#CBD5E1", color=EDGE, width=1.2)
    c.polygon([(x - 1.05, 4.95), (x + 1.05, 4.95), (x + 1.05, 6.0), (x - 1.05, 6.0)], fill="white", color=EDGE, width=1.0)
    c.text((x, 5.47), STRUT + "beans, fish", gap=0)
    assert top > 7.3
    for x, rows in ((2.35, ("iron(II) gluconate", "ferrous gluconate", "E 579")), (6.75, ("disodium EDTA", "tetrasodium EDTA", "etidronate (a phosphonate)")),
                    (11.15, ("calcium disodium EDTA", "E 385", "citric acid, E 330, E 331"))):
        c.rounded_rect(x - 2.05, 0.95, x + 2.05, 3.55, 0.12, fill="white", color="#0F6868", width=1.2)
        for j, row in enumerate(rows):
            c.text((x, 2.95 - 0.7 * j), STRUT + row, gap=0)
    for x, word in ((2.35, "a metal and its ligand"), (6.75, "a claw"), (11.15, "a claw, or a small one")):
        c.text((x, 0.45), STRUT + word, gap=0, color="#0F6868")


@figure("i2-13-problem-three-drawings", size=(FULL, 2.1), aspect="auto", kind="particles",
        alt="Three drawings. A: a large disc in a bowl that is open at the top, one water in the opening, with arrows to and fro. B: the bowl is closed all round, the waters stay "
            "outside. C: the bowl stands empty, and the disc lies among waters.")
def drawings(c):
    page(c, FULL, 2.1)
    for j, name in enumerate("ABC"):
        x = 2.3 + 4.43 * j
        c.rounded_rect(x - 2.0, 0.2, x + 2.0, 5.1, 0.15, fill=SEA, color="light", width=1.0)
        c.text((x - 1.65, 4.7), STRUT + rf"\textbf{{{name}}}", gap=0)
        o = (x, 2.1)
        lone = name == "C"
        lo, turn = {"A": (140, 260), "B": (90, 360), "C": (140, 260)}[name]
        mid = (x - 0.75, 1.55) if lone else o
        c.path([(mid[0] + 0.88 * math.cos(math.radians(lo + turn * k / 60)), mid[1] + 0.88 * math.sin(math.radians(lo + turn * k / 60))) for k in range(61)],
               color="#1D4ED8", width=5.0)
        metal = (x + 0.95, 3.2) if lone else o
        disc(c, metal, "Gd", 0.42)
        if name == "A":
            water(c, (x, 2.9), 0.24)
            water(c, (x - 1.2, 3.75), 0.24)
            water(c, (x + 1.2, 3.75), 0.24)
            curl(c, (x - 0.95, 3.6), (x - 0.25, 3.1), 0.1, hue=WATER_HUE, width=1.2)
            curl(c, (x + 0.25, 3.1), (x + 0.95, 3.6), 0.1, hue=WATER_HUE, width=1.2)
            rest = ((-1.6, 1.0), (1.6, 1.1), (0.1, 4.35), (-1.55, 2.5), (1.6, 2.4))
        elif name == "B":
            rest = ((-1.3, 3.6), (0.0, 3.75), (1.3, 3.55), (-1.55, 1.0), (1.55, 1.1), (1.5, 2.3), (-1.5, 2.4), (0.75, 4.45))
        else:
            for k in range(8):
                t = math.radians(45 * k)
                water(c, (metal[0] + 0.7 * math.cos(t), metal[1] + 0.7 * math.sin(t)), 0.24)
            rest = ((-1.2, 3.4), (-0.35, 4.3), (1.5, 1.2), (0.65, 0.75), (-0.75, 1.55))
        for u, v in rest:
            water(c, (x + u, v), 0.24)


def line(x, y, long, seed, high=0.3):
    """A made-up line of writing: loops that say nothing."""
    rng = random.Random(seed)
    pts, u = [], 0.0
    while u < long:
        h = high * rng.choice((0.5, 0.5, 0.6, 1.0))
        w = rng.uniform(0.16, 0.24)
        for k in range(13):
            t = 2 * math.pi * k / 12
            pts.append((x + u + w * k / 12 + 0.06 * math.sin(t), y + h * (1 - math.cos(t)) / 2))
        u += w
    return pts


@figure("i2-13-problem-two-inks", size=(FULL, 2.0), aspect="auto", kind="drawing",
        alt="The same letter three times. In daylight two dark lines, the upper one with a brown edge. Under light of 1000 nanometres the upper line has nearly gone, the lower one is black. "
            "From behind the upper line shows through in brown with cracks, the lower one not at all.")
def inks(c):
    page(c, FULL, 2.0)
    for j, title in enumerate(("in daylight", "under light of 1000 nm", "from behind")):
        x0 = 0.25 + 4.42 * j
        c.polygon([(x0, 0.3), (x0 + 4.1, 0.3), (x0 + 4.1, 4.2), (x0, 4.2)], fill="#E7E5E4" if j == 1 else PAPER, color="#A8A29E" if j == 1 else FIBRE, width=1.2)
        c.text((x0 + 2.05, 4.65), STRUT + title, gap=0)
        up, down = line(x0 + 0.4, 2.7, 3.2, 4), line(x0 + 0.4, 1.1, 3.2, 9)
        if j == 0:
            c.path(up, color="#C79A63", width=5.2)
            c.path(up, color=INK, width=2.4)
            c.path(down, color="#1B1B1B", width=2.4)
        elif j == 1:
            c.path(up, color="#D3D0CE", width=2.4)
            c.path(down, color="#1B1B1B", width=2.4)
        else:
            back = [(2 * x0 + 4.1 - px, py) for px, py in up]
            c.path(back, color="#C79A63", width=5.2)
            c.path(back, color="#8A5A2B", width=2.0)
            for k in (14, 52, 97, 150):
                if k + 2 < len(back):
                    px, py = back[k]
                    c.path([(px - 0.12, py + 0.42), (px + 0.03, py + 0.15), (px - 0.05, py - 0.05), (px + 0.09, py - 0.3)], color="white", width=2.4)
                    c.path([(px - 0.12, py + 0.42), (px + 0.03, py + 0.15), (px - 0.05, py - 0.05), (px + 0.09, py - 0.3)], color="#57534E", width=0.7)


@figure("i2-13-problem-three-pictures-of-blood", size=(FULL, 2.45), aspect="auto", kind="orbital",
        alt="Three columns P, W and M. Each has boxes of iron below and of oxygen above. P: three pairs, and one pair. W: two pairs and one single electron up, one single electron down on the "
            "oxygen, and one more in a pair. M: iron with two single electrons up, oxygen with two single electrons down.")
def blood(c):
    page(c, FULL, 2.45)
    # t2g and eg of the iron; the two outer orbitals of the oxygen
    pictures = (("P", "iron(II)", "oxygen", ("ud", "ud", "ud"), ("", ""), ("ud", "")),
                ("W", "iron(III)", "oxygen, one more", ("ud", "ud", "u"), ("", ""), ("ud", "d")),
                ("M", "iron(II)", "oxygen", ("ud", "ud", "u"), ("u", ""), ("d", "d")))
    sums = []
    for j, (name, iron, oxygen, low, high, top) in enumerate(pictures):
        x = 2.4 + 4.35 * j
        n = sum(len(s) for s in low + high)
        assert n == (5 if name == "W" else 6) and sum(len(s) for s in top) == (3 if name == "W" else 2)
        sums.append(sum(s.count("u") - s.count("d") for s in low + high + top))
        c.text((x, 5.85), STRUT + rf"\textbf{{{name}}}", gap=0)
        for row, y, hue in ((low, 1.35, IRON2 if "III" not in iron else IRON3), (high, 2.65, "#7C3AED"), (top, 4.35, OXYGEN)):
            for k, s in enumerate(row):
                a = x + (k - (len(row) - 1) / 2) * 0.78
                c.segment((a - 0.31, y), (a + 0.31, y), color=hue, width=2.2)
                if s:
                    if s == "d":
                        c.arrow((a, y + 0.6), (a, y + 0.08), color="ink", width=1.2)
                    else:
                        boxes.spin(c, a, y + 0.27, s, height=0.55)
        c.text((x, 0.75), STRUT + iron, gap=0, color=IRON3 if "III" in iron else IRON2)
        c.text((x, 5.35), STRUT + oxygen, gap=0, color=OXYGEN)
        if j:
            c.segment((x - 2.17, 0.5), (x - 2.17, 6.0), color="light", width=1.0)
    assert sums == [0, 0, 0]


@figure("i2-13-problem-a-ligand-for-every-metal", size=(FULL, 2.5), aspect="auto", kind="graph",
        alt="A graph with six bars for manganese, iron, cobalt, nickel, copper and zinc. The bars rise from manganese to copper and fall to zinc, but cobalt is a little higher than nickel. The "
            "axis goes from 8 to 26. Above it stand the words: a computer foretold them.")
def bars(c):
    page(c, FULL, 2.5)
    values = {"Mn": 12.4, "Fe": 14.8, "Co": 18.9, "Ni": 18.3, "Cu": 21.6, "Zn": 16.9}
    assert abs(values["Co"] - values["Ni"] - 0.6) < 1e-9
    x0, low, high = 1.7, 0.85, 5.1
    y = lambda v: low + (v - 8) / 18 * (high - low)
    for v in (8, 14, 20, 26):
        c.segment((x0, y(v)), (12.8, y(v)), color="light", width=0.8)
        c.text((x0 - 0.15, y(v)), STRUT + str(v), pos="left", gap=0)
    for k, (metal, v) in enumerate(values.items()):
        a = x0 + 0.55 + 1.85 * k
        c.polygon([(a, low), (a + 1.1, low), (a + 1.1, y(v)), (a, y(v))], fill=tint(METALS[metal], 0.45), color=METALS[metal], width=1.2)
        c.text((a + 0.55, low - 0.35), STRUT + metal + "²⁺", gap=0)
    c.segment((x0, low), (12.8, low), color="ink", width=1.2)
    c.segment((x0, low), (x0, high), color="ink", width=1.2)
    c.text((0.35, 5.75), STRUT + r"log \textit{K}", pos="right", gap=0)
    c.text((7.2, 5.75), STRUT + r"\textit{a computer foretold them}", gap=0)


@figure("i2-13-answer-lost-on-the-way", size=(FULL, 2.7), aspect="auto", kind="graph",
        alt="Two falling curves against the half-life of the loss, from 0.1 hour to 10,000 hours. The lower one is for a vessel that empties by half in 90 minutes, the upper one for 30 hours. At 10 hours "
            "they stand at 13 and 75 per cent, at 240 hours at 0.6 and 11 per cent.")
def lost(c):
    page(c, FULL, 2.7)
    f = Frame(c, 1.6, 1.3, 12.9, 6.1, (-1, 4), (0, 1))
    f.axes((-1, 0, 1, 2, 3, 4), (0, 0.25, 0.5, 0.75, 1), "half-life of the loss, hours", "part that is lost", xl=["0.1", "1", "10", "100", "1000", r"10\,000"],
           yl=[rf"{v}\,\%" for v in (0, 25, 50, 75, 100)])
    part = lambda out, u: out / (out + 10.0**u)
    for out, hue, word, u in ((1.5, IRON2, "empties by half in 90 minutes", 0.15), (30.0, CHAIN, "empties by half in 30 hours", 1.62)):
        f.curve(lambda u, out=out: part(out, u), color=hue, width=2.2)
        for t in (10, 240):
            c.circle(f.at(math.log10(t), part(out, math.log10(t))), 0.09, fill="white", color=hue, width=1.4)
    assert [round(100 * part(o, math.log10(t)), 1) for o in (1.5, 30.0) for t in (10, 240)] == [13.0, 0.6, 75.0, 11.1]
    c.text((f.x(-0.95), f.y(0.33)), STRUT + "empties by half", pos="right", gap=0, color=IRON2)
    c.text((f.x(-0.95), f.y(0.23)), STRUT + "in 90 minutes", pos="right", gap=0, color=IRON2)
    c.text((f.x(1.75), f.y(0.56)), STRUT + "empties by half in 30 hours", pos="right", gap=0, color=CHAIN)
    for out, t, word, u, v in ((1.5, 10, r"13\,\%", 0.0, 0.3), (30.0, 10, r"75\,\%", 0.1, 0.25), (1.5, 240, r"0.6\,\%", -0.95, 0.24), (30.0, 240, r"11\,\%", 0.05, 0.28)):
        p = f.at(math.log10(t), part(out, math.log10(t)))
        c.label((p[0] + u, p[1] + v), word, pos="right", gap=0, size="footnotesize", tick=True)


@figure("i2-13-summary-passports-at-work", size=(FULL, 2.9), aspect="auto", kind="drawing",
        alt="A table of five jobs with four columns: neighbours, gap, spin and electrons, strength and time. The filled field is the last but one for the ink, the blue; the last for the "
            "platinum and the extraction together with the gap; both of the last two for the contrast agent.")
def passports(c):
    page(c, FULL, 2.9)
    assert round(PHOTON / 700) == 171
    columns = (("neighbours", 2.55), ("gap", 2.55), ("electrons, spin", 2.9), ("strength, time", 2.95))
    rows = (("ink", ("O", "", "gives one to air", ""), {2}, IRON3),
            ("blue", ("C and N", "large and small", "one goes over", ""), {2}, "#1D3F8F"),
            ("platinum", ("2 N, 2 Cl", "", "", "12 hours"), {0, 3}, "#475569"),
            ("contrast", ("8 hands, 1 water", "", "seven single", "years; 108 ns"), {2, 3}, IRON2),
            ("extraction", ("O, or O and N", "beside water's", "", "turned by acid"), {1, 3}, "#92400E"))
    x0, top, h = 2.25, 6.35, 1.08
    x = x0
    left = []
    for name, wide in columns:
        c.text((x + wide / 2, top + 0.42), STRUT + rf"\textbf{{{name}}}", gap=0)
        left.append((x, wide))
        x += wide
    assert x < 13.4
    for j, (job, fields, main, hue) in enumerate(rows):
        y = top - h * (j + 1)
        c.text((2.05, y + h / 2), STRUT + rf"\textbf{{{job}}}", pos="left", gap=0, color=hue)
        for k, ((a, wide), words) in enumerate(zip(left, fields)):
            c.rounded_rect(a + 0.06, y + 0.08, a + wide - 0.06, y + h - 0.08, 0.08, fill=tint(hue, 0.7) if k in main else "white", color=hue if k in main else "light",
                           width=1.5 if k in main else 0.9)
            if words:
                c.text((a + wide / 2, y + h / 2), STRUT + words, gap=0)

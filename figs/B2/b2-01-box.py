"""B2, Chapter 1: the closed box, the heats for a mole and for a gram, and the oxygen."""

import math

from _b2_01 import (
    ALCOHOL,
    FAT,
    FULL,
    GREY,
    HEAT,
    INK,
    NARROW,
    PROTEIN,
    ROWS,
    SUGAR,
    WATER,
    bars,
    card,
    figure,
    flame,
    nut,
    page,
    per_gram,
    rect,
    tint,
    words,
)
from chb.figlib import Canvas
from chb.figlib.molecules import skeletal, structure
from chb.figlib.particles import molecule


def bomb(c, x, y, k=1.0, inside=True):
    """A steel vessel in a tub of water, with its foot at (x, y)."""
    rect(c, x - 1.5 * k, y, x + 1.5 * k, y + 2.6 * k, "#E5E7EB", "#6B7280", 1.0)
    rect(c, x - 1.3 * k, y + 0.2 * k, x + 1.3 * k, y + 2.35 * k, tint(WATER, 0.6))
    c.rounded_rect(x - 0.75 * k, y + 0.45 * k, x + 0.75 * k, y + 1.95 * k, 0.15 * k, color="#374151", width=1.0, fill="#9CA3AF")
    c.rounded_rect(x - 0.55 * k, y + 0.62 * k, x + 0.55 * k, y + 1.72 * k, 0.1 * k, color="#374151", width=0.7, fill="white")
    rect(c, x - 0.9 * k, y + 1.78 * k, x + 0.9 * k, y + 2.02 * k, "#6B7280", "#374151", 0.8)
    if inside:
        c.path([(x - 0.28 * k, y + 0.9 * k), (x - 0.2 * k, y + 0.76 * k), (x + 0.2 * k, y + 0.76 * k), (x + 0.28 * k, y + 0.9 * k)], color=INK, width=1.0)


def plate(c, x, y, k=1.0):
    for a, b, fill in ((2.0 * k, 0.55 * k, "white"), (1.35 * k, 0.34 * k, "#F3F4F6")):
        c.polygon([(x + a * math.cos(t * math.pi / 30), y + b * math.sin(t * math.pi / 30)) for t in range(60)], fill=fill, color="#6B7280", width=1.0)


def thermometer(c, x, y, h, red):
    c.segment((x, y + 0.1), (x, y + h), color="#6B7280", width=4.0)
    c.segment((x, y + 0.1), (x, y + h), color="white", width=2.6)
    c.segment((x, y), (x, y + red), color=HEAT, width=1.8)
    c.point((x, y), color=HEAT, r=2.6)


@figure("b2-01-opening-two-nuts", size=(FULL, 2.0), kind="drawing",
        alt="Left: a nut with a flame inside a closed vessel of steel. The vessel stands in a tub of water with a thermometer, and wavy arrows go from the vessel into the water. Under it: 25 kilojoules, all at once. Right: a nut of the same size on a plate, with a question mark and the words 25 kilojoules, and where are they?")
def opening(c):
    page(c, FULL, 2.0)
    bomb(c, 3.2, 1.05, 1.3)
    nut(c, 3.2, 2.12, 0.3)
    flame(c, 3.2, 2.28, 0.8)
    thermometer(c, 4.75, 1.9, 2.7, 1.9)
    for y in (2.0, 2.9):
        c.arrow((2.15, y), (1.65, y), color=HEAT, width=1.3)
    words(c, 3.2, 0.5, "in the steel: 25 kJ, all at once")
    c.segment((6.75, 0.4), (6.75, 4.7), color="#CBD5E1", width=0.8)
    plate(c, 10.0, 1.75)
    nut(c, 10.0, 1.95, 0.42)
    words(c, 10.0, 3.6, "?", HEAT, size="Large")
    words(c, 10.0, 0.5, "on the plate: 25 kJ, and where are they?")


@figure("b2-01-three-views-two-nuts", size=(FULL, 2.6), kind="three-views",
        alt="Three panels. What you see: a nut in a flame above, and a nut on a plate below. What the particles do: glucose and six molecules of oxygen above, and six molecules of carbon dioxide and six of water below, with an arrow between them. What the symbols say: two levels, start and end. A straight arrow falls from one to the other, and a staircase goes down beside it. Both have the same height.")
def three(c):
    page(c, FULL, 2.6)
    for k, name in enumerate(("what you see", "what the particles do", "what one writes")):
        x0 = 0.15 + 4.42 * k
        card(c, x0, 0.15, x0 + 4.3, 5.7)
        words(c, x0 + 2.15, 6.1, name)
    nut(c, 2.3, 3.75, 0.5)
    flame(c, 2.3, 3.98, 1.3)
    plate(c, 2.3, 1.3, 0.85)
    nut(c, 2.3, 1.45, 0.42)
    m = 6.72
    words(c, m, 5.3, r"$\mathrm{C_6H_{12}O_6}$ and 6 $\mathrm{O_2}$")
    c.rounded_rect(m - 1.95, 3.95, m - 0.85, 4.75, 0.2, color=SUGAR, width=1.2, fill=tint(SUGAR, 0.8))
    words(c, m - 1.4, 4.35, "sugar")
    for k in range(6):
        molecule(c, (m - 0.3 + 0.88 * (k % 3), 4.68 - 0.62 * (k // 3)), "O2", 0.17, 25 * k)
    c.arrow((m, 3.65), (m, 3.0), color=INK, width=1.4)
    for k in range(6):
        molecule(c, (m - 1.5 + 0.0 + 0.95 * (k % 2), 2.55 - 0.6 * (k // 2)), "CO2", 0.16, 12 * (k % 3) - 10)
        molecule(c, (m + 0.75 + 0.8 * (k % 2), 2.55 - 0.63 * (k // 2)), "H2O", 0.15, 12 * (k % 3) - 12)
    words(c, m, 0.55, r"6 $\mathrm{CO_2}$ and 6 $\mathrm{H_2O}$")
    x = 9.0
    c.segment((x + 0.3, 4.8), (x + 4.0, 4.8), color=INK, width=1.6)
    c.segment((x + 0.3, 1.0), (x + 4.0, 1.0), color=INK, width=1.6)
    words(c, x + 2.15, 5.15, "food and oxygen")
    words(c, x + 2.15, 0.58, r"$\mathrm{CO_2}$ and water")
    c.arrow((x + 0.95, 4.75), (x + 0.95, 1.08), color=HEAT, width=2.0)
    words(c, x + 1.1, 1.5, "flame", HEAT, pos="right")
    pts, n = [(x + 1.6, 4.8)], 6
    for k in range(n):
        u, v = pts[-1]
        pts += [(u + 0.36, v), (u + 0.36, v - 3.8 / n)]
    c.path(pts, color=GREY, width=1.6)
    words(c, x + 3.95, 3.95, "body", GREY, pos="left")


@figure("b2-01-field-bomb", size=(FULL, 2.8), kind="apparatus",
        alt="A cut through a bomb calorimeter. In the middle is a steel vessel with a lid and a small dish with the substance. Around it is water in a tub, with a stirrer and a thermometer, and around the tub is a thick coat. Lines lead to the words: thermometer, coat that keeps the room out, water, vessel of steel with oxygen, stirrer, the weighed substance.")
def field(c):
    page(c, FULL, 2.8)
    x, y = 6.7, 0.45
    c.rounded_rect(x - 2.75, y, x + 2.75, y + 5.35, 0.25, color="#8B7355", width=1.0, fill="#E7DCC8")
    rect(c, x - 2.1, y + 0.55, x + 2.1, y + 4.9, "white", "#6B7280", 1.0)
    rect(c, x - 2.0, y + 0.65, x + 2.0, y + 4.35, tint(WATER, 0.62))
    c.rounded_rect(x - 1.05, y + 1.0, x + 1.05, y + 3.6, 0.2, color="#374151", width=1.0, fill="#9CA3AF")
    c.rounded_rect(x - 0.78, y + 1.25, x + 0.78, y + 3.2, 0.15, color="#374151", width=0.8, fill="white")
    rect(c, x - 1.2, y + 3.25, x + 1.2, y + 3.62, "#6B7280", "#374151", 0.8)
    c.path([(x - 0.4, y + 1.85), (x - 0.28, y + 1.6), (x + 0.28, y + 1.6), (x + 0.4, y + 1.85)], color=INK, width=1.3)
    c.polygon([(x - 0.24, y + 1.66), (x + 0.24, y + 1.66), (x, y + 1.95)], fill=SUGAR, color=None)
    thermometer(c, x + 1.6, y + 2.2, 4.15, 1.6)
    c.segment((x - 1.6, y + 1.5), (x - 1.6, y + 6.1), color=INK, width=1.4)
    for s in (1.5, 2.5):
        c.segment((x - 1.9, y + s - 0.1), (x - 1.3, y + s + 0.1), color=INK, width=2.2)
    said = (
        (0.1, 6.0, "stirrer", (x - 1.65, y + 5.7)), (0.1, 4.6, "water", (x - 1.75, y + 3.9)),
        (0.1, 3.1, "coat: keeps the room out", (x - 2.45, y + 2.65)), (0.1, 1.5, "vessel of steel", (x - 0.95, y + 1.2)),
    )
    for u, v, t, q in said:
        long = t.startswith("coat")
        words(c, u, v, "coat: keeps" if long else t, pos="right")
        if long:
            words(c, u, v - 0.45, "the room out", pos="right")
        c.segment((2.55 if t != "water" else 1.4, v), q, color=GREY, width=0.7)
    for v, t, more, q in ((6.0, "thermometer", "", (x + 1.7, y + 5.7)), (4.0, "oxygen, more", "than it needs", (x + 0.5, y + 2.8)), (1.7, "the weighed", "substance", (x + 0.15, y + 1.75))):
        words(c, 10.55, v, t, pos="right")
        if more:
            words(c, 10.55, v - 0.45, more, pos="right")
        c.segment((10.4, v), q, color=GREY, width=0.7)


@figure("b2-01-per-mole-per-gram", size=(FULL, 2.5), kind="graph",
        alt="Two bar charts of four substances. For one mole: glucose 2805 kilojoules, palmitic acid 9978, ethanol 1368, alanine 1621. For one gram: glucose 15.6 kilojoules, palmitic acid 38.9, ethanol 29.7, alanine 18.2.")
def twice(c):
    page(c, FULL, 2.5)
    names = (("glucose", "glucose", SUGAR), ("palmitic acid", "palmitic", FAT), ("ethanol", "ethanol", ALCOHOL), ("alanine", "alanine", PROTEIN))
    for x0, title, top, value, form in ((0.4, "for one mole, in kJ", 9978, lambda n: ROWS[n][0], "{:.0f}"), (7.0, "for one gram, in kJ", 38.9, per_gram, "{:.1f}")):
        words(c, x0 + 3.0, 5.95, title)
        c.segment((x0, 0.95), (x0 + 6.0, 0.95), color=INK, width=0.8)
        for k, (n, short, ink) in enumerate(names):
            v = value(n)
            bars(c, x0 + 0.78 + 1.48 * k, 0.95, 0.95, 4.2 * v / top, ink, form.format(v))
            words(c, x0 + 0.78 + 1.48 * k, 0.55, short)


@figure("b2-01-where-the-oxygen-counts", size=(FULL, 2.2), kind="drawing",
        alt="Two rows of boxes whose areas are in proportion to masses. One gram of glucose has 0.40 grams of carbon, 0.07 of hydrogen and 0.53 of oxygen, and it takes 1.07 grams of oxygen from the air. One gram of palmitic acid has 0.75 grams of carbon, 0.13 of hydrogen and 0.12 of oxygen, and it takes 2.87 grams of oxygen from the air.")
def oxygen(c):
    page(c, FULL, 2.2)
    red, u = "#DC2626", 2.72
    rows = (("1 g of glucose", (0.400, 0.067, 0.533), 1.066, 3.55), ("1 g of palmitic acid", (0.749, 0.126, 0.125), 2.870, 0.95))
    assert abs(6 * 12.011 / 180.16 - 0.400) < 1e-3 and abs(23 * 32 / 256.42 - 2.870) < 1e-3 and abs(32 / 256.42 - 0.125) < 1e-3
    for name, parts, air, y in rows:
        x = 0.3
        words(c, x, y + 1.42, name, pos="right")
        words(c, 0.3 + u + 0.4, y + 1.42, f"oxygen that it needs from the air: {air:.2f} g", pos="right")
        for v, ink, k, t in zip(parts, ("#374151", "#9CA3AF", red), (0.35, 0.5, 0.45), ("C", "H", "O"), strict=True):
            rect(c, x, y, x + u * v, y + 1.1, tint(ink, k), ink, 0.8)
            if u * v > 0.3:
                words(c, x + u * v / 2, y + 0.55, t)
            x += u * v
        c.path([(0.3, y), (0.3 + u, y), (0.3 + u, y + 1.1), (0.3, y + 1.1), (0.3, y)], color=INK, width=1.8)
        x = 0.3 + u + 0.4
        rect(c, x, y, x + u * air, y + 1.1, tint(red, 0.72), red, 0.8)
        words(c, x + u * air / 2, y + 0.55, "O", red)
    words(c, 0.3, 0.42, "narrow box between C and O: hydrogen", GREY, pos="right")


@figure("b2-01-check-which-fuel", size=(NARROW, 1.3), kind="structure",
        alt="The formulas of three molecules beside each other: ethane, ethanol and acetic acid. Each has two carbon atoms. They have no, one and two atoms of oxygen.")
def which(c):
    page(c, NARROW, 1.3)
    for x, name, words_ in ((1.9, "ethane", "ethane"), (6.0, "ethanol", "ethanol"), (10.2, "acetic-acid", "acetic acid")):
        m = structure(f"structures/{name}.yaml")
        b = skeletal(Canvas(), m, bond=1.0, letters="all").box
        skeletal(c, m, at=(x - (b[0] + b[2]) / 2, 2.0 - (b[1] + b[3]) / 2), bond=1.0, letters="all")
        words(c, x, 0.45, words_)


"""B2, Chapter 1: two roads from one start to one end, the label, and what protein leaves behind."""

import math

from _b2_01 import (
    CARBON,
    FAT,
    FULL,
    GREY,
    HEAT,
    INK,
    LESS,
    NARROW,
    PROTEIN,
    RIGHT,
    SUGAR,
    WRONG,
    Plot,
    card,
    cross,
    figure,
    hook,
    model,
    near,
    page,
    rect,
    tint,
    words,
)
from chb.figlib.molecules import row, skeletal, structure

# twelve invented steps for one mole of glucose, in kJ. Two of them go up. Their sum is the measured heat
STEPS = (-60, 40, -210, -95, -430, 55, -520, -150, -640, -75, -480, -240)
assert sum(STEPS) == -2805 and len(STEPS) == 12


@figure("b2-01-same-start-same-end", size=(FULL, 2.4), kind="drawing",
        alt="Three cards. Equal at the start, with a hook: the fuel, the oxygen. Equal at the end, with a hook: carbon dioxide, water as a liquid, nothing left half burned. May be different: time, number of steps, helpers, light, how hot it gets on the way.")
def same(c):
    page(c, FULL, 2.4)
    cards = (
        ("equal at the start", RIGHT, ("the fuel", "the oxygen")),
        ("equal at the end", RIGHT, ("carbon dioxide", "water as a liquid", "nothing half burned")),
        ("may be different", GREY, ("the time", "the number of steps", "the helpers, the light", "how hot it gets")),
    )
    for k, (title, ink, said) in enumerate(cards):
        x0 = 0.15 + 4.42 * k
        card(c, x0, 0.3, x0 + 4.3, 5.8, ink, tint(ink, 0.94), 1.2)
        words(c, x0 + 2.15, 5.3, title, ink)
        c.segment((x0 + 0.3, 4.9), (x0 + 4.0, 4.9), color=ink, width=0.8)
        for j, t in enumerate(said):
            y = 4.2 - 0.95 * j
            if k < 2:
                hook(c, x0 + 0.5, y, 0.18)
            else:
                c.circle((x0 + 0.5, y), 0.12, color=GREY, width=1.2, fill="white")
            words(c, x0 + 0.85, y, t, pos="right")


@figure("b2-01-many-small-steps", size=(FULL, 2.9), kind="graph",
        alt="A graph of enthalpy. On the left one arrow falls from glucose and oxygen by 2805 kilojoules to carbon dioxide and water. On the right a staircase with twelve steps of different height goes from the same level to the same level. Two of the steps go up.")
def steps(c):
    page(c, FULL, 2.9)
    top, low = 6.2, 1.1
    k = (top - low) / 2805
    c.segment((0.6, top), (13.1, top), color=GREY, width=0.8, dash="dashed")
    c.segment((0.6, low), (13.1, low), color=GREY, width=0.8, dash="dashed")
    words(c, 2.0, top + 0.4, "glucose and oxygen")
    words(c, 2.4, low - 0.45, "carbon dioxide and water")
    c.arrow((2.0, top - 0.04), (2.0, low + 0.05), color=HEAT, width=2.4)
    words(c, 2.25, 3.9, "one step:", HEAT, pos="right")
    words(c, 2.25, 3.4, "2805 kJ", HEAT, pos="right")
    x, y, w = 5.2, top, 0.62
    for s in STEPS:
        c.segment((x, y), (x + w, y), color=INK, width=2.0)
        new = y + k * s
        up = s > 0
        c.arrow((x + w, y + (0.02 if up else -0.02)), (x + w, new), color=WRONG if up else CARBON, width=1.3)
        x, y = x + w, new
    c.segment((x, y), (x + 0.4, y), color=INK, width=2.0)
    assert abs(y - low) < 1e-6
    words(c, 13.1, 5.7, "twelve steps, two of them up:", pos="left")
    words(c, 13.1, 5.2, "2805 kJ again", pos="left")
    model(c, 13.1, 0.55, "the heights of the twelve are invented")


@figure("b2-01-check-two-roads", size=(NARROW, 2.4), kind="graph",
        alt="A graph of enthalpy with two roads from one level, glucose and oxygen. The first arrow falls by 2805 kilojoules to carbon dioxide and water. The second one falls by a small amount with a question mark, to ethanol, carbon dioxide and oxygen. From there a dashed arrow falls by 2 times 1368 kilojoules to the bottom.")
def check(c):
    page(c, NARROW, 2.4)
    top, low, mid = 5.0, 0.95, 4.35
    c.segment((0.5, top), (11.6, top), color=INK, width=1.6)
    words(c, 3.2, top + 0.4, "glucose and oxygen")
    c.segment((0.5, low), (11.6, low), color=INK, width=1.6)
    words(c, 6.0, low - 0.45, "carbon dioxide and water")
    c.arrow((2.2, top - 0.05), (2.2, low + 0.05), color=HEAT, width=2.2)
    words(c, 2.4, 2.9, "first road: 2805 kJ", HEAT, pos="right")
    c.segment((6.6, mid), (11.6, mid), color=INK, width=1.6)
    c.arrow((7.2, top - 0.04), (7.2, mid + 0.04), color=SUGAR, width=1.8)
    words(c, 7.4, 4.68, "second road: ?", SUGAR, pos="right")
    words(c, 9.1, mid - 0.4, r"ethanol, $\mathrm{CO_2}$ and oxygen")
    c.arrow((7.2, mid - 0.05), (7.2, low + 0.05), color=GREY, width=1.4, dash="dashed")
    words(c, 7.4, 2.4, r"2 $\times$ 1368 kJ", GREY, pos="right")


@figure("b2-01-read-a-label", size=(FULL, 2.7), kind="drawing",
        alt="A label of an invented biscuit. Fat 6.0 grams, of which saturates 2.5 grams, carbohydrate 20 grams, of which sugars 8.0 grams, protein 2.0 grams, energy 596 kilojoules, 142 kilocalories. Beside three of the lines stands a sum: 37 times 6.0 is 222, 17 times 20 is 340, 17 times 2.0 is 34. The lines of which are grey and have the words: counted already.")
def label(c):
    page(c, FULL, 2.7)
    near(37 * 6 + 17 * 20 + 17 * 2, 596, 0)
    near(596 / 4.184, 142, 0)
    card(c, 0.4, 0.3, 6.6, 6.6, INK, "white", 1.6)
    words(c, 3.5, 6.15, "one biscuit, invented")
    c.segment((0.7, 5.75), (6.3, 5.75), color=INK, width=1.4)
    lines = (
        ("fat", "6.0 g", r"37 $\times$ 6.0", "222 kJ", FAT), ("of which saturates", "2.5 g", "", "", None),
        ("carbohydrate", "20 g", r"17 $\times$ 20", "340 kJ", SUGAR), ("of which sugars", "8.0 g", "", "", None),
        ("protein", "2.0 g", r"17 $\times$ 2.0", "34 kJ", PROTEIN),
    )
    for k, (name, mass, sum_, kj, ink) in enumerate(lines):
        y = 5.3 - 0.8 * k
        words(c, 0.75 if ink else 1.15, y, name, INK if ink else GREY, pos="right")
        words(c, 6.25, y, mass, INK if ink else GREY, pos="left")
        if ink:
            c.arrow((6.75, y), (7.7, y), color=ink, width=1.3)
            words(c, 7.95, y, sum_, ink, pos="right")
            words(c, 12.6, y, kj, ink, pos="left")
        else:
            words(c, 7.95, y, "counted already", GREY, pos="right")
    c.segment((0.7, 1.55), (6.3, 1.55), color=INK, width=1.0)
    words(c, 0.75, 1.05, "energy", pos="right")
    words(c, 6.25, 1.05, "596 kJ, 142 kcal", pos="left")
    c.segment((10.6, 1.55), (12.65, 1.55), color=INK, width=1.0)
    words(c, 12.6, 1.05, "596 kJ", pos="left")


@figure("b2-01-three-factors", size=(FULL, 2.6), kind="graph",
        alt="Points on an axis from 0 to 45 kilojoules for one gram, in three rows. Fat: the factor 37 and, close to it, milk fat at 38.5 and palmitic acid at 38.9. Carbohydrate: the factor 17 between glucose at 15.6, table sugar at 16.5 and starch at 17.4. Protein: the factor 17 far to the left of a stripe from 22.9 to 24.9 for proteins in the bomb.")
def factors(c):
    page(c, FULL, 2.6)
    p = Plot(c, (2.7, 1.25, 13.1, 5.7), (0, 45), (0, 3))
    p.axes(range(0, 46, 5), (), "heat of one gram, in kJ", "", left=False, grid=False)
    near(5.48 * 4.184, 22.9, 1)
    near(5.95 * 4.184, 24.9, 1)
    rows = (("fat", 37, (38.5, 38.9), FAT, 2.5), ("carbohydrate", 17, (15.6, 16.5, 17.4), SUGAR, 1.5), ("protein", 17, (), PROTEIN, 0.5))
    for name, f, found, ink, y in rows:
        words(c, 2.5, p.v(y), name, ink, pos="left")
        c.segment((p.u(0), p.v(y) - 0.45), (p.u(45), p.v(y) - 0.45), color="#D5DAE0", width=0.6)
        u = p.u(f)
        c.segment((u, p.v(y) - 0.38), (u, p.v(y) + 0.32), color=ink, width=3.2)
        words(c, u, p.v(y) + 0.55, f"factor {f}", ink)
        p.dots(found, [y - 0.12] * len(found), 2.3, HEAT)
    u, w, v = p.u(22.9), p.u(24.9), p.v(0.5)
    rect(c, u, v - 0.25, w, v + 0.15, tint(HEAT, 0.6), HEAT, 0.8)
    words(c, w + 0.2, v - 0.05, "proteins in the bomb", HEAT, pos="right")
    words(c, p.u(39.6), p.v(2.38), "in the bomb", HEAT, pos="right")
    words(c, p.u(18.5), p.v(1.38), "in the bomb: glucose, sugar, starch", HEAT, pos="right")


@figure("b2-01-protein-leaves-urea", size=(FULL, 2.3), kind="drawing",
        alt="A reaction in formulas: two molecules of alanine and six of oxygen become five of carbon dioxide, five of water and one of urea. The urea has a frame and the words: can still burn, 635 kilojoules for a mole.")
def urea(c):
    page(c, FULL, 2.3)
    ala, ox, co2, water, u = (structure(f"structures/{n}.yaml") for n in ("alanine-l", "oxygen", "carbon-dioxide", "water", "urea"))
    out = row(c, [2, ala, "+", 6, ox, "->", 5, co2, "+", 5, water, "+", u], at=(0.25, 3.3), gap=0.2, draw=lambda c, m, **kw: skeletal(c, m, **kw, **({"letters": "all"} if m is co2 else {})), bond=0.8)
    x0, y0, x1, y1 = out[-1].box
    c.rounded_rect(x0 - 0.12, y0 - 0.2, x1 + 0.12, y1 + 0.2, 0.15, color=PROTEIN, width=1.4)
    words(c, x1 + 0.1, y0 - 0.65, "urea: has all the nitrogen,", PROTEIN, pos="left")
    words(c, x1 + 0.1, y0 - 1.15, "and can still burn, 635 kJ/mol", PROTEIN, pos="left")
    words(c, 1.5, y0 - 0.65, "alanine")


@figure("b2-01-check-a-label", size=(LESS, 2.1), kind="drawing",
        alt="A table with three invented labels for 100 grams. A: fat 1.0 gram, carbohydrate 48 grams, protein 9.0 grams, energy 1006 kilojoules. B: fat 26 grams, carbohydrate 4.0 grams, protein 25 grams, energy 935 kilojoules. C: fat 30 grams, carbohydrate 57 grams, protein 8.0 grams, energy 2215 kilojoules.")
def three_labels(c):
    page(c, LESS, 2.1)
    foods = (("A", 1.0, 48, 9.0, 1006), ("B", 26, 4.0, 25, 935), ("C", 30, 57, 8.0, 2215))
    for k, (name, f, h, p, e) in enumerate(foods):
        x0 = 0.15 + 4.2 * k
        right = 37 * f + 17 * h + 17 * p
        assert (abs(right - e) < 1) == (name != "B") and (name != "B" or abs(17 * (f + h + p) - e) < 1)
        card(c, x0, 0.25, x0 + 4.05, 5.05, INK, "white", 1.3)
        words(c, x0 + 2.02, 4.6, name)
        c.segment((x0 + 0.25, 4.25), (x0 + 3.8, 4.25), color=INK, width=1.0)
        said = (("fat", f), ("carbohydrate", h), ("protein", p))
        for j, (t, v) in enumerate(said):
            words(c, x0 + 0.3, 3.8 - 0.7 * j, t, pos="right")
            words(c, x0 + 3.75, 3.8 - 0.7 * j, (f"{v:.1f}" if v < 10 else f"{v:.0f}") + " g", pos="left")
        c.segment((x0 + 0.25, 1.55), (x0 + 3.8, 1.55), color=INK, width=1.0)
        words(c, x0 + 0.3, 0.95, "energy", pos="right")
        words(c, x0 + 3.75, 0.95, f"{e} kJ", pos="left")


@figure("b2-01-error-energy-in-the-nut", size=(FULL, 2.4), kind="drawing",
        alt="Left, crossed out: a nut that is cut open and has a yellow juice inside with the word energy. Right, with a hook: two levels. The upper one has a nut and oxygen, the lower one has carbon dioxide and water. An arrow between them has the words 25 kilojoules.")
def error(c):
    page(c, FULL, 2.4)
    c.polygon([(3.1 + 1.7 * math.cos(t * math.pi / 30), 3.1 + 1.05 * math.sin(t * math.pi / 30)) for t in range(60)], fill="#C68642", color="#7A4A17", width=1.4)
    c.polygon([(3.1 + 1.35 * math.cos(t * math.pi / 30), 3.1 + 0.75 * math.sin(t * math.pi / 30)) for t in range(60)], fill="#FDE047", color="#A16207", width=0.8)
    words(c, 3.1, 3.1, "energy")
    cross(c, 0.7, 5.3, 0.25)
    words(c, 3.1, 0.7, "a juice in the nut")
    c.segment((6.45, 0.5), (6.45, 5.6), color="#CBD5E1", width=0.8)
    hook(c, 7.2, 5.3, 0.25)
    c.segment((7.3, 4.3), (12.9, 4.3), color=INK, width=1.8)
    words(c, 10.1, 4.7, "1 g of nut and oxygen")
    c.segment((7.3, 1.6), (12.9, 1.6), color=INK, width=1.8)
    words(c, 10.1, 1.2, "carbon dioxide and water")
    c.arrow((9.4, 4.25), (9.4, 1.67), color=HEAT, width=2.4)
    words(c, 9.65, 2.95, "25 kJ", HEAT, pos="right")
    words(c, 10.1, 0.5, "a distance between two levels")

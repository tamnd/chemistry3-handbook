"""I1, Chapter 13, Section 4: Minamata, the three kinds of mercury, the way through a lake, the air, the treaty, and thallium.

Safety: the drawings show harm, people and rules. None of them shows how a substance is used, won or given, and none has an amount that harms.
"""

import math
import random

from chb.figlib import FULL, figure, tint
from chb.figlib import elements as el
from chb.figlib import physics as ph

from _i1_13 import AIR, MARK, MINED, UP, box, bust, cross, fish, frame, light, lines, oval, page, rect, words

COLOURS = "real"   # dark mode of the site keeps them

SEA = tint(UP, 0.72)
HARM = "#D9480F"


# ----------------------------------------------------------------------------------------------------------- small drawings
def cat(c, x, y, s, fill="#A8937A"):
    """A cat that sits, s high, its feet at (x, y)."""
    oval(c, (x, y + 0.3 * s), 0.24 * s, 0.31 * s, fill=fill, width=0.8)
    c.path([(x + 0.2 * s, y + 0.06 * s), (x + 0.42 * s, y + 0.08 * s), (x + 0.5 * s, y + 0.3 * s), (x + 0.42 * s, y + 0.45 * s)], width=2.0, color="ink")
    for d in (-1, 1):
        c.polygon([(x + d * 0.05 * s, y + 0.86 * s), (x + d * 0.17 * s, y + 1.03 * s), (x + d * 0.19 * s, y + 0.74 * s)], fill=fill, width=0.8)
    c.circle((x, y + 0.72 * s), 0.2 * s, fill=fill, width=0.8)
    for d in (-1, 1):
        c.circle((x + d * 0.08 * s, y + 0.75 * s), 0.025 * s, fill="ink", width=0.3)


def plant(c, x, y, s, pipe=True):
    """A factory s wide with its lower left corner at (x, y)."""
    c.polygon([(x, y), (x, y + 0.5 * s), (x + 0.2 * s, y + 0.65 * s), (x + 0.2 * s, y + 0.5 * s), (x + 0.4 * s, y + 0.65 * s), (x + 0.4 * s, y + 0.5 * s),
               (x + 0.6 * s, y + 0.65 * s), (x + 0.6 * s, y)], fill="#C9CED6", width=0.8)
    rect(c, x + 0.68 * s, y, x + 0.82 * s, y + 0.95 * s, fill="#AEB5C0", width=0.8)
    if pipe:
        c.segment((x + 0.6 * s, y + 0.08 * s), (x + 1.05 * s, y + 0.08 * s), color="#6B7280", width=3)


def cloud(c, x, y, s, fill=AIR, color="muted"):
    for u, v, r in ((-0.55, 0, 0.34), (-0.2, 0.2, 0.42), (0.25, 0.18, 0.4), (0.6, -0.02, 0.32), (0.05, -0.1, 0.42), (-0.3, -0.12, 0.34), (0.35, -0.14, 0.34)):
        c.circle((x + u * s, y + v * s), r * s, fill=fill, color=None)


def home(c, x, y, s):
    """A house s wide with its lower left corner at (x, y)."""
    rect(c, x, y, x + s, y + 0.62 * s, fill="#F1E3CF", width=0.9)
    c.polygon([(x - 0.1 * s, y + 0.62 * s), (x + 1.1 * s, y + 0.62 * s), (x + 0.5 * s, y + 1.05 * s)], fill="#B45309", width=0.9)


# -------------------------------------------------------------------------------------------------------------- Minamata
@figure("i1-13-minamata", size=(FULL, 3.1), kind="story",
        alt="A line of time from 1956 to 1997 with six numbered cards. 1, 1956: the first patient. 2, November 1956: fish from the bay is the way. 3, 1959: ten cats in the factory are fed with its waste. "
            "4, 1968: the source ends and the cause is named. 5, 1974 to 1990: the mud is dug out. 6, 1997: the nets come down. The piece from 1956 to 1968 is coloured, with the words twelve years; the piece from 1974 to 1990 is marked as the cleaning.")
def minamata(c):
    page(c, FULL, 3.1)
    w, h = 4.32, 2.95

    def x(year):
        return 0.75 + (year - 1956) * 12.0 / 42

    y = 3.95
    c.segment((x(1956), y), (x(1997.9), y), width=2.0)
    rect(c, x(1956), y - 0.13, x(1968), y + 0.13, fill=HARM, width=0.8)
    rect(c, x(1974), y - 0.13, x(1990), y + 0.13, fill=tint(MARK, 0.55), width=0.8)
    cards = ((1, 1956.0, "1956", "the first patient"), (2, 1956.9, "Nov 1956", "fish is the way"), (3, 1959, "1959", "ten cats are fed"),
             (4, 1968, "1968", "the source ends"), (5, 1982, "1974 to 1990", "the mud is dug out"), (6, 1997, "1997", "the nets come down"))
    for n, year, when, what in cards:
        i, top = (n - 1) % 3, n <= 3
        x0 = 0.04 + i * (w + 0.21)
        y0 = 4.83 if top else 0.05
        box(c, x0, y0, x0 + w, y0 + h)
        words(c, x0 + 0.2, y0 + h - 0.38, f"{n}", "right", MARK)
        words(c, x0 + w / 2, y0 + h - 0.38, when)
        words(c, x0 + w / 2, y0 + 0.32, what)
        edge = y0 if top else y0 + h
        anchor = x0 + (0.4 if n == 1 else 0.35 if n == 2 else 0.35 if n == 3 else w / 2)
        c.path([(x(year), y + (0.2 if top else -0.2)), (anchor, edge)], color="muted", width=0.8)
        c.circle((x(year), y), 0.11, fill="white", color=MARK, width=1.6)
        m, b = x0 + w / 2, y0 + 0.72
        if n == 1:
            ph.person(c, (m, b), 1.6)
        elif n == 2:
            rect(c, x0 + 0.3, b, x0 + w - 0.3, b + 1.45, fill=SEA, color=None)
            fish(c, m - 0.7, b + 0.95, 0.5)
            fish(c, m + 0.75, b + 0.45, 0.5, left=True)
        elif n == 3:
            for i in range(10):
                cat(c, m - 1.28 + 0.64 * (i % 5), b + 0.85 - 0.78 * (i // 5), 0.68)
        elif n == 4:
            plant(c, m - 1.2, b, 1.75)
            cross(c, m + 0.35, b - 0.05, m + 0.95, b + 0.4, width=2.2)
        elif n == 5:
            rect(c, x0 + 0.3, b + 0.45, x0 + w - 0.3, b + 1.1, fill=SEA, color=None)
            rect(c, x0 + 0.3, b, x0 + w - 0.3, b + 0.45, fill="#8B6B4A", color=None)
            c.path([(m - 1.0, b + 1.3), (m - 0.1, b + 1.6), (m + 0.45, b + 0.75)], width=2.4)
            c.polygon([(m + 0.2, b + 0.75), (m + 0.75, b + 0.75), (m + 0.65, b + 0.35), (m + 0.3, b + 0.35)], fill="#E3B505", width=0.8)
        else:
            rect(c, x0 + 0.3, b, x0 + w - 0.3, b + 1.2, fill=SEA, color=None)
            for i in range(9):
                c.segment((m - 0.35 - 0.16 * i, b + 0.35), (m - 0.35 - 0.16 * i, b + 1.35), color="muted", width=0.6, dash="dashed")
            for i in range(6):
                c.segment((m - 1.65, b + 0.35 + 0.2 * i), (m - 0.35, b + 0.35 + 0.2 * i), color="muted", width=0.6, dash="dashed")
            fish(c, m + 0.75, b + 0.6, 0.5)
    words(c, 1.75, y - 0.42, "twelve years", color=HARM)
    words(c, x(1982), y + 0.42, "cleaning", color=MARK)


# --------------------------------------------------------------------------------------------------- the three kinds
@figure("i1-13-three-kinds-of-mercury", size=(FULL, 3.5), kind="drawing",
        alt="Three fields, each with a head and a trunk. First, the metal, Hg: it is breathed; the lungs and the brain are marked; tremor, bad sleep, a changed mood. Second, the salts, Hg 2 plus: "
            "they are swallowed; the gut and the kidneys are marked; harm to the gut and the kidneys. Third, the methyl compound, CH3Hg plus: it is eaten with fish; the brain is marked; numb hands, narrow sight, unsteady walk.")
def three_kinds(c):
    page(c, FULL, 3.5)
    w = 4.32
    kinds = (("the metal", r"\mathrm{Hg}", "breathed as a vapour", ("tremor, bad sleep,", "a changed mood")),
             ("the salts", r"\mathrm{Hg}^{2+}", "swallowed", ("pain in the gut,", "harm to the kidneys")),
             ("the methyl compound", r"\mathrm{CH_3Hg}^{+}", "eaten with fish", ("numb hands, narrow", "sight, unsteady walk")))
    for i, (name, formula, way, signs) in enumerate(kinds):
        x0 = 0.04 + i * (w + 0.21)
        m = x0 + w / 2
        box(c, x0, 0.05, x0 + w, 8.8)
        words(c, m, 8.4, name)
        c.label((m, 7.85), formula, pos="center", gap=0, color=MARK)
        words(c, m, 7.25, way, color="muted")
        place = bust(c, m, 1.55, 5.2)
        off = "#E1E5EA"
        for a, side in zip(place["lungs"], (-1, 1), strict=True):
            oval(c, a, 0.36, 0.78, 8 * side, fill=HARM if i == 0 else off, color="muted", width=0.7)
        for a, side in zip(place["kidneys"], (-1, 1), strict=True):
            oval(c, a, 0.2, 0.34, -14 * side, fill=HARM if i == 1 else off, color="muted", width=0.7)
        oval(c, (m, 1.95), 0.3, 0.27, fill=HARM if i == 1 else off, color="muted", width=0.7)
        oval(c, place["brain"], 0.48, 0.3, fill=HARM if i in (0, 2) else off, color="muted", width=0.7)
        lips = (m, place["brain"][1] - 0.62)
        if i == 0:
            cloud(c, x0 + 0.62, lips[1] - 0.1, 0.42)
            c.arrow((x0 + 1.05, lips[1] - 0.02), (lips[0] - 0.14, lips[1]), width=1.4)
            c.arrow((m + 0.45, 4.6), (m + 0.12, 5.8), width=1.4)
        elif i == 1:
            for u, v in ((0.4, 0.05), (0.62, 0.14), (0.55, -0.12), (0.78, -0.03)):
                rect(c, x0 + u - 0.07, lips[1] + v - 0.07, x0 + u + 0.07, lips[1] + v + 0.07, fill="white", width=0.7)
            c.arrow((x0 + 1.0, lips[1]), (lips[0] - 0.14, lips[1]), width=1.4)
            c.arrow((m, 5.0), (m, 2.4), width=1.4)
        else:
            fish(c, x0 + 0.68, lips[1] + 0.02, 0.34)
            c.arrow((x0 + 1.12, lips[1]), (lips[0] - 0.14, lips[1]), width=1.4)
            c.arrow((m, 3.2), (m, 5.75), width=1.4)
        lines(c, m, 1.05, signs)


@figure("i1-13-up-the-food-chain", size=(FULL, 2.6), kind="graph",
        alt="Four rows with a bar for each. Water: 1, no bar. Tiny plants: 10 to the 5. Tiny animals: 10 to the 5.5. Fish: 10 to the 6.5, the longest bar. Marks under the bars stand one step apart for each factor of ten.")
def food_chain(c):
    page(c, FULL, 2.6)
    x0, k = 4.55, 1.1
    for d in range(8):
        c.segment((x0 + k * d, 1.0), (x0 + k * d, 6.3), color="light", width=0.7)
        c.label((x0 + k * d, 0.95), "1" if d == 0 else rf"10^{{{d}}}", pos="below", gap=3, size="footnotesize")
    c.segment((x0, 1.0), (x0, 6.3), width=1.0)
    for n, (name, p, words_) in enumerate((("water", 0, "1"), ("tiny plants", 5, "10^{5}"), ("tiny animals", 5.5, "10^{5.5}"), ("fish", 6.5, "10^{6.5}"))):
        y = 5.65 - 1.28 * n
        words(c, 1.75, y, name, "right")
        if p:
            rect(c, x0, y - 0.36, x0 + k * p, y + 0.36, fill=tint(HARM, 0.75 - 0.2 * n))
        c.label((x0 + k * p, y), words_, pos="right", gap=5)
        if n == 0:
            c.polygon([(0.85, y + 0.42), (1.08, y - 0.02), (0.98, y - 0.3), (0.72, y - 0.3), (0.62, y - 0.02)], fill=SEA, width=0.8)
        elif n == 1:
            for u, v in ((-0.3, 0.1), (0.05, 0.25), (0.33, 0.02), (-0.05, -0.15), (0.2, -0.3), (-0.35, -0.25)):
                oval(c, (0.85 + u, y + v), 0.13, 0.08, 40 * u * 5, fill="#5AA469", width=0.6)
        elif n == 2:
            for u, v in ((-0.28, 0.12), (0.28, -0.12)):
                oval(c, (0.85 + u, y + v), 0.2, 0.13, 20, fill="#E8B9A0", width=0.7)
                for d in (-0.12, 0, 0.12):
                    c.segment((0.85 + u + d, y + v - 0.1), (0.85 + u + d - 0.06, y + v - 0.27), width=0.6)
                c.segment((0.85 + u + 0.17, y + v + 0.06), (0.85 + u + 0.32, y + v + 0.24), width=0.6)
        else:
            fish(c, 0.9, y, 0.52)
    words(c, x0 + 3.5 * k, 0.12, "times as much as in the water", color="muted")
    for n in range(3):
        c.arrow((0.85, 5.0 - 1.28 * n), (0.85, 4.86 - 1.28 * n), color="muted", width=1.2)


@figure("i1-13-mercury-in-the-air", size=(FULL, 2.9), kind="graph",
        alt="Left, a graph of mercury from the mines of the world in tonnes for each year from 1900 to 2022. It rises in steps to a peak of 10,400 in 1971 and falls to about 1000 to 4000 after 2000. Right, ten bars for the "
            "sources in the air in 2015, in tonnes: small gold mines 838, coal for power 292, cement 233, other metals 228, waste 147, coal in industry 126, large gold mines 85, plastics 58, coal in homes 56, burning wood 52.")
def in_the_air(c):
    page(c, FULL, 2.9)
    f = frame(c, (1900, 2025), (0, 11), (0.75, 0.8, 5.7, 6.3), xticks=(1900, 1950, 2000), yticks=(0, 2, 4, 6, 8, 10), name=r"\text{from mines, 1000 t}")
    c.path([f(y, v / 1000) for y, v in sorted(MINED.items())], color=MARK, width=1.6)
    top = max(MINED, key=MINED.get)
    assert top == 1971 and MINED[top] == 10400
    c.circle(f(top, MINED[top] / 1000), 0.09, fill=MARK, width=0.5)
    c.label(f(top, MINED[top] / 1000), "1971", pos="left", gap=5, size="footnotesize")
    words(c, 6.4, 6.72, "into the air in 2015, t", "right")
    rows = (("small gold mines", 838), ("coal for power", 292), ("cement", 233), ("other metals", 228), ("waste", 147), ("coal in industry", 126),
            ("large gold mines", 84.5), ("making plastics", 58.2), ("coal in homes", 55.8), ("burning wood, straw", 51.9))
    total = sum(v for _, v in rows)
    assert 2090 < total < 2230, total
    for n, (name, v) in enumerate(rows):
        y = 6.05 - 0.6 * n
        words(c, 9.45, y, name, "left")
        rect(c, 9.6, y - 0.2, 9.6 + 0.0036 * v, y + 0.2, fill=HARM if n == 0 else tint("muted", 0.4), width=0.8)
        c.label((9.6 + 0.0036 * v, y), f"{math.floor(v + 0.5)}", pos="right", gap=4, size="footnotesize")


# ------------------------------------------------------------------------------------------------------------- people
@figure("i1-13-gold-miners-and-mercury", size=(FULL, 2.6), kind="drawing",
        alt="A grey cloud of mercury vapour stands over a village. Three arrows go from it: to a man with a helmet, to a house with a mother and a child beside it, and to a river with a fish. Under each stands what it does: "
            "tremor and weak lungs, a child whose brain is still growing, methylmercury in the fish.")
def miners(c):
    page(c, FULL, 2.6)
    cloud(c, 6.7, 5.45, 1.75)
    words(c, 6.7, 5.5, "mercury vapour")
    c.segment((0.1, 1.75), (9.3, 1.75), color="muted", width=1.0)
    ph.person(c, (1.9, 1.75), 2.0)
    head = (1.9, 1.75 + 2.0 * (0.78 + 0.13))
    c.polygon([(head[0] + 0.27 * math.cos(math.radians(a)), head[1] + 0.03 + 0.27 * math.sin(math.radians(a))) for a in range(0, 181, 12)], fill="#E3B505", width=0.8)
    home(c, 5.1, 1.75, 1.75)
    ph.person(c, (7.45, 1.75), 1.75)
    ph.person(c, (8.15, 1.75), 1.0)
    rect(c, 9.75, 1.2, 13.35, 2.75, fill=SEA, color=None)
    fish(c, 11.5, 1.95, 0.7, fill="#C9CED6")
    for a, b in (((5.3, 5.0), (2.35, 3.75)), ((6.7, 4.55), (6.9, 3.75)), ((8.15, 5.0), (11.3, 3.0))):
        c.arrow(a, b, color=HARM, width=2.0)
    lines(c, 1.9, 1.2, ("the miner:", "tremor, weak lungs"), dy=0.45)
    lines(c, 6.7, 1.2, ("the family: a child’s", "brain is still growing"), dy=0.45)
    lines(c, 11.5, 0.75, ("the river: methyl", "mercury in the fish"), dy=0.45)


@figure("i1-13-glove-that-did-not-hold", size=(0.95 * FULL, 2.5), kind="drawing",
        alt="Left, a glove as a layer between two kinds of drops above and the skin below. The blue drops stay on top. Orange drops have gone through and are inside the layer and on the skin side. Right, the rule: a glove for each substance, looked up in a table; better, another substance.")
def glove(c):
    page(c, 0.95 * FULL, 2.5)
    rng = random.Random(4)
    rect(c, 0.1, 0.35, 6.9, 1.75, fill="#F2D3BC", color=None)
    rect(c, 0.1, 2.35, 6.9, 3.4, fill="#EDEFF2", color="ink", width=1.0)
    c.segment((3.5, 0.35), (3.5, 5.6), color="muted", width=0.8, dash="dashed")
    for i in range(9):
        c.circle((0.5 + 0.33 * i, 3.66 + 0.42 * (i % 2) + rng.uniform(0, 0.12)), 0.17, fill=UP, width=0.7)
    for i in range(9):
        c.polygon([(3.72 + 0.36 * i + u, y + v) for u, v in ((0, 0.2), (0.19, -0.12), (-0.19, -0.12))
                   for y in ((4.05 if i % 3 == 0 else 2.85 if i % 3 == 1 else 1.95),)], fill=HARM, width=0.7)
    for x in (3.9, 4.98, 6.06):
        c.arrow((x, 3.7), (x, 2.2), color=HARM, width=1.2)
    words(c, 1.8, 5.35, "one substance")
    words(c, 5.2, 5.35, "another one")
    words(c, 1.8, 4.7, "stays out", color=UP)
    words(c, 5.2, 4.7, "goes through", color=HARM)
    words(c, 1.8, 2.87, "the glove")
    words(c, 1.8, 1.05, "the skin")
    box(c, 7.25, 0.35, 12.75, 5.7, color=MARK, width=1.4)
    words(c, 10.0, 5.25, "The rule since then", color=MARK)
    lines(c, 7.55, 4.5, ("For each substance", "look up its own glove."), "right")
    lines(c, 7.55, 3.2, ("Know how long it holds,", "and change it in time."), "right")
    lines(c, 7.55, 1.9, ("Best of all, work with", "another substance."), "right")


@figure("i1-13-treaty-of-2013", size=(FULL, 1.9), kind="story",
        alt="A line of time from 1950 to 2025. 1956: the first patient. January 2013: the text is agreed. October 2013: signed in Kumamoto. 2017: in force. September 2024: 151 countries. A bracket from 1956 to 2017 says 61 years.")
def treaty(c):
    page(c, FULL, 1.9)

    def x(year):
        return 0.9 + (year - 1956) * 11.0 / 70

    y = 2.1
    c.arrow((0.3, y), (13.2, y), width=1.6)
    rect(c, x(1956), y - 0.12, x(2017), y + 0.12, fill=tint(HARM, 0.45), width=0.8)
    for year in (1956, 2013.05, 2017, 2024.7):
        c.circle((x(year), y), 0.12, fill="white", color=MARK, width=1.8)
    c.brace((x(1956), y + 0.3), (x(2017), y + 0.3), "61 years", math=False)
    lines(c, 0.2, 1.4, ("1956: the first patient", "in Minamata"), "right")
    lines(c, x(2013) - 0.35, 1.4, ("2013: agreed,", "signed in October"), "left")
    c.segment((x(2013.05), y - 0.14), (x(2013) - 0.9, 1.6), color="muted", width=0.7)
    words(c, x(2017) - 0.1, 0.35, "2017: in force", "left")
    c.path([(x(2017), y - 0.14), (x(2017), 0.55)], color="muted", width=0.7)
    lines(c, 13.35, 3.9, ("2024:", "151 countries"), "left")
    c.segment((x(2024.7), y + 0.14), (x(2024.7), 3.2), color="muted", width=0.7)
    assert 2017 - 1956 == 61


# -------------------------------------------------------------------------------------------------------- the thermometer
@figure("i1-13-check-broken-thermometer", size=(0.95 * FULL, 2.7), kind="story",
        alt="Six cards with proposals of different people. A: fetch the vacuum cleaner. B: everybody else and the cat leave the room. C: sweep it up with a broom. D: open the window, shut the inner doors. "
            "E: wash it down the sink. F: call the poison centre. Nothing on the cards says which are right.")
def broken(c):
    page(c, 0.95 * FULL, 2.7)
    w, h = 4.1, 3.3
    cards = (("A", "“I fetch the vacuum", "cleaner.”"), ("B", "“Everybody else goes", "out, the cat too.”"), ("C", "“I sweep it up with", "a broom.”"),
             ("D", "“Window open, doors", "to the house shut.”"), ("E", "“We wash it down", "the sink.”"), ("F", "“I call the poison", "centre.”"))
    for n, (name, one, two) in enumerate(cards):
        x0, y0 = 0.04 + (n % 3) * (w + 0.2), 3.48 - (n // 3) * (h + 0.1)
        box(c, x0, y0, x0 + w, y0 + h)
        words(c, x0 + 0.3, y0 + h - 0.35, name, color=MARK)
        lines(c, x0 + w / 2, y0 + 0.78, (one, two))
        m, b = x0 + w / 2, y0 + 1.25
        if n == 0:
            rect(c, m - 0.95, b + 0.12, m + 0.05, b + 0.75, fill="#9DB4C8", width=0.9)
            for d in (-0.75, -0.15):
                c.circle((m + d, b + 0.1), 0.13, fill="ink", width=0.5)
            c.path([(m + 0.05, b + 0.5), (m + 0.45, b + 1.2), (m + 0.75, b + 1.35), (m + 1.05, b + 0.15)], color="muted", width=2.4)
            c.segment((m + 0.85, b + 0.05), (m + 1.35, b + 0.05), width=3.6)
        elif n == 1:
            rect(c, m + 0.55, b, m + 1.25, b + 1.55, fill="#C08552", width=0.9)
            c.circle((m + 0.7, b + 0.75), 0.05, fill="ink", width=0.4)
            ph.person(c, (m - 0.7, b), 1.5)
            cat(c, m - 0.05, b, 0.6)
            c.arrow((m - 0.35, b + 1.65), (m + 0.5, b + 1.65), width=1.4)
        elif n == 2:
            c.segment((m + 0.7, b + 1.75), (m - 0.1, b + 0.6), color="#8B5E34", width=3)
            c.polygon([(m - 0.2, b + 0.72), (m + 0.08, b + 0.5), (m - 0.25, b), (m - 0.85, b + 0.32)], fill="#E3B505", width=0.8)
        elif n == 3:
            rect(c, m - 1.0, b + 0.15, m - 0.05, b + 1.55, fill=SEA, width=0.9)
            c.polygon([(m - 0.05, b + 0.15), (m + 0.32, b), (m + 0.32, b + 1.7), (m - 0.05, b + 1.55)], fill="white", width=0.9)
            for d in (0.55, 0.9, 1.25):
                c.arrow((m + 0.3, b + d), (m - 0.75, b + d), color=MARK, width=1.4)
        elif n == 4:
            c.polygon([(m - 1.0, b + 0.95), (m + 1.0, b + 0.95), (m + 0.75, b + 0.35), (m - 0.75, b + 0.35)], fill="white", width=1.0)
            c.path([(m, b + 0.35), (m, b + 0.12), (m + 0.3, b), (m + 0.7, b)], color="muted", width=2.6)
            c.path([(m - 0.7, b + 0.95), (m - 0.7, b + 1.6), (m - 0.1, b + 1.6), (m - 0.1, b + 1.4)], color="muted", width=2.8)
            c.segment((m - 0.1, b + 1.35), (m - 0.1, b + 0.6), color=UP, width=1.8)
        else:
            c.rounded_rect(m - 0.45, b, m + 0.45, b + 1.65, 0.12, fill="#3B4654", color="ink", width=0.9)
            rect(c, m - 0.36, b + 0.25, m + 0.36, b + 1.45, fill="white", width=0.5)
            for i in range(9):
                c.circle((m - 0.2 + 0.2 * (i % 3), b + 0.5 + 0.22 * (i // 3)), 0.05, fill=MARK, width=0.3)


@figure("i1-13-thallium-story", size=(FULL, 2.4), kind="story",
        alt="Three fields. First, 1861: a black band with one bright green line at 535 nanometres. Second, two balls of nearly one size at a gap in the wall of a cell, "
            "a potassium ion and a thallium ion. Third, 1972: a tin with a rat on its label, crossed out, with the words banned as rat bait.")
def thallium(c):
    page(c, FULL, 2.4)
    w = 4.32
    for i, (top, low) in enumerate((("1861", "one green line"), ("in a body", "taken for potassium"), ("1972", "banned as rat bait"))):
        x0 = 0.04 + i * (w + 0.21)
        box(c, x0, 0.05, x0 + w, 6.0)
        words(c, x0 + w / 2, 5.6, top)
        words(c, x0 + w / 2, 0.42, low)
    rect(c, 0.35, 2.0, 4.05, 4.4, fill="#14171B")
    at = 0.35 + 3.7 * (535 - 400) / 300
    rect(c, at - 0.045, 2.0, at + 0.045, 4.4, fill=light(535), color=None)
    c.label((at, 1.95), r"535\ \mathrm{nm}", pos="below", gap=4, size="footnotesize")
    x0 = 4.57
    for y0, y1 in ((0.95, 2.55), (3.75, 5.2)):
        rect(c, x0 + 1.9, y0, x0 + 2.42, y1, fill="#E8B9A0", width=0.9)
    el.atom(c, (x0 + 0.72, 4.05), "K", r=0.5, charge=1)
    el.atom(c, (x0 + 0.82, 2.35), "Tl", r=0.54, charge=1)
    c.arrow((x0 + 1.3, 3.8), (x0 + 3.1, 3.3), width=1.4)
    c.arrow((x0 + 1.42, 2.6), (x0 + 3.1, 3.05), color=HARM, width=1.8)
    words(c, x0 + 3.35, 4.6, "the cell")
    x0, m = 9.1, 9.1 + w / 2
    rect(c, m - 1.0, 1.35, m + 1.0, 4.6, fill="#D9C7A0")
    oval(c, (m, 4.6), 1.0, 0.2, fill="#C4AE80", width=0.9)
    oval(c, (m - 0.08, 2.85), 0.5, 0.28, fill="#6B7280", width=0.8)
    c.circle((m + 0.47, 2.95), 0.2, fill="#6B7280", width=0.8)
    c.circle((m + 0.4, 3.17), 0.09, fill="#6B7280", width=0.6)
    c.path([(m - 0.55, 2.8), (m - 0.85, 2.65), (m - 0.75, 2.35), (m - 0.5, 2.3)], width=1.6, color="#6B7280")
    cross(c, m - 1.45, 1.25, m + 1.45, 4.85)

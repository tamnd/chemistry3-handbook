"""B1, Chapter 14, Sections 5 and 6: two ways to go on without air, and the kitchen lab with two open glasses of yeast."""

import numpy as np
from _b1 import DNA, WRONG, page, tint
from _b1_14 import GREY, HOT, RING, SUGAR, Frame, bar, rows, say
from chb.figlib import FULL, figure

COLOURS = "real"
SUCROSE, CO2, GAS = 342.30, 44.01, 24.47                   # g/mol, g/mol, L/mol at 25 °C
MOST = 20 / SUCROSE * 4 * CO2                              # g of CO2 from 20 g of sugar: water cuts it into two, and each gives two
assert round(MOST, 1) == 10.3 and round(MOST / CO2 * GAS, 1) == 5.7
YEAST = "#B08D57"


@figure("b1-14-two-ways-to-go-on", size=(FULL, 3.0), kind="map",
        alt="From glucose an arrow goes to two pyruvates, and two NAD+ become two NADH. Then the way forks. Up, in yeast: two CO2 leave, and two ethanal take the hydrogen and become two ethanol. "
            "Down, in a muscle: the two pyruvates take the hydrogen and become two lactate. Both ways give two NAD+ back.")
def ways(c):
    page(c, FULL, 3.0)

    def box(x, y, words, w, colour=RING, strong=False):
        c.rounded_rect(x - w / 2, y - 0.38, x + w / 2, y + 0.38, 0.12, color=colour, width=1.5 if strong else 1.0, fill=tint(colour, 0.85))
        say(c, x, y, words)

    def carrier(x0, x1, y, side, a, b):
        """The carrier beside an arrow: it comes with the words a and goes with the words b."""
        t = np.linspace(0, np.pi, 24)
        pts = [((x0 + x1) / 2 - (x1 - x0) / 2 * np.cos(u), y + side * 0.62 * (1 - np.sin(u)) + side * 0.12) for u in t]
        c.path(pts[:-1], color=DNA, width=1.4)
        c.arrow(pts[-3], pts[-1], color=DNA, width=1.4)
        say(c, x0 - 0.1, y + side * 1.05, a, DNA)
        say(c, x1 + 0.1, y + side * 1.05, b, DNA)

    y = 3.8
    box(1.1, y, "glucose", 1.75, SUGAR)
    c.arrow((2.1, y), (4.55, y), color=RING, width=2.2)
    carrier(2.6, 4.0, y, 1, "2 NAD$^+$", "2 NADH")
    say(c, 3.35, y - 0.4, "2 ATP won", "mutedtext")
    box(5.6, y, "2 pyruvate", 1.95, SUGAR)
    up, down = 5.7, 1.6
    c.arrow((5.9, y + 0.48), (7.0, up - 0.2), color=RING, width=2.2)
    c.path([(5.9, y - 0.48), (6.95, down + 0.12), (7.2, down), (7.4, down)], color=RING, width=2.2)
    say(c, 5.95, 5.15, "2 CO$_2$", HOT, "left")
    c.arrow((6.2, 4.95), (5.95, 5.45), color=HOT, width=1.6)
    say(c, 5.3, 6.6, "yeast", "ink", "right")
    say(c, 5.3, 0.75, "a muscle", "ink", "right")
    box(7.95, up, "2 ethanal", 1.75)
    c.arrow((8.95, up), (11.35, up), color=RING, width=2.2)
    carrier(9.45, 10.85, up, 1, "2 NADH", "2 NAD$^+$")
    box(12.35, up, "2 ethanol", 1.85, RING, True)
    c.arrow((7.3, down), (11.35, down), color=RING, width=2.2)
    carrier(9.45, 10.85, down, 1, "2 NADH", "2 NAD$^+$")
    box(12.35, down, "2 lactate", 1.85, RING, True)


@figure("b1-14-lab-two-cups-of-yeast", size=(FULL, 2.8), kind="apparatus",
        alt="Two tall open glasses on a tray, each with 150 millilitres of water and yeast. In glass S, with sugar, a high foam stands on the water, and a ruler outside measures it. In glass 0, without sugar, "
            "there is a thin layer. A kitchen scale stands beside the tray, and a card says: not for drinking.")
def glasses(c):
    page(c, FULL, 2.8)
    c.path([(0.5, 1.35), (0.7, 0.95), (8.5, 0.95), (8.7, 1.35)], color="ink", width=1.8)
    rng = np.random.default_rng(6)
    for x, name, foam in ((1.6, "S", 2.3), (5.6, "0", 0.35)):
        w, y0 = 1.9, 1.05
        bar(c, x, y0, w, 1.5, None, "#EAD9B5")
        bar(c, x, y0 + 1.5, w, foam, None, "#F7EFDC")
        placed = []
        for _ in range(900):
            r = rng.uniform(0.05, 0.13)
            p = (rng.uniform(x + r + 0.03, x + w - r - 0.03), rng.uniform(y0 + 1.5 + r, y0 + 1.5 + foam - r))
            if all((p[0] - a) ** 2 + (p[1] - b) ** 2 > (r + q) ** 2 for a, b, q in placed):
                placed.append((*p, r))
                c.circle(p, r, fill="white", color=YEAST, width=0.5)
        c.path([(x, 6.1), (x, y0), (x + w, y0), (x + w, 6.1)], color="ink", width=1.5)
        c.segment((x, y0 + 1.5), (x + w, y0 + 1.5), color=YEAST, width=1.0)
        say(c, x + w / 2, y0 + 0.75, name)
        say(c, x + w / 2, 0.45, "with 20 g of sugar" if name == "S" else "without sugar", "mutedtext")
    # the ruler at the glass S
    bar(c, 3.65, 1.35, 0.42, 4.6, GREY, "#FEF9C3", 0.9)
    for k in range(16):
        y = 1.55 + 0.28 * k
        c.segment((3.65, y), (3.65 + (0.24 if k % 5 == 0 else 0.13), y), color="ink", width=0.7)
    say(c, 4.25, 5.35, "foam", "mutedtext", "right")
    c.segment((3.5, 4.85), (4.65, 4.85), color="muted", width=0.7, dash="dashed")
    # the scale and the card
    bar(c, 9.3, 0.95, 3.5, 0.75, "ink", tint(GREY, 0.75), 1.3)
    bar(c, 9.55, 1.7, 3.0, 0.14, "ink", tint(GREY, 0.4), 1.0)
    bar(c, 10.3, 1.12, 1.5, 0.4, "ink", "white", 0.8)
    say(c, 11.05, 1.32, "0.0 g")
    c.rounded_rect(9.5, 3.4, 12.7, 5.0, 0.1, color=WRONG, width=1.6, fill="white")
    rows(c, 11.1, 4.2, ["not for", "drinking"], WRONG, step=0.5)
    say(c, 11.05, 0.45, "kitchen scale", "mutedtext")


@figure("b1-14-lab-foam-against-time", size=(FULL, 2.8), kind="graph",
        alt="Left: an empty graph, foam in centimetres from 0 to 10 against the time from 0 to 45 minutes. Right: one bar of 10.3 grams of CO2, the most that 20 grams of sugar can give, and an empty dashed place "
            "beside it for the own result.")
def graph(c):
    page(c, FULL, 2.8)
    at = Frame(c, (1.0, 1.4, 7.4, 6.2), (0, 45), (0, 10), range(0, 46, 5), range(0, 11, 2), "time in minutes", "height of the foam, cm")
    for t in range(5, 46, 5):
        c.segment(at(t, 0), at(t, 10), color="light", width=0.5)
    b = Frame(c, (9.2, 1.4, 13.2, 6.2), (0, 2), (0, 12), (), range(0, 13, 2), "", "mass of CO$_2$, g")
    p, q = b(0.2, 0), b(0.8, MOST)
    bar(c, p[0], p[1], q[0] - p[0], q[1] - p[1], SUGAR, tint(SUGAR, 0.65))
    say(c, (p[0] + q[0]) / 2, q[1] + 0.27, "10.3")
    rows(c, (p[0] + q[0]) / 2, 0.85, ["the most", "possible"])
    p, q = b(1.2, 0), b(1.8, 4)
    c.path([(p[0], p[1]), (p[0], q[1]), (q[0], q[1]), (q[0], p[1])], color=GREY, width=1.0, dash="dashed")
    say(c, (p[0] + q[0]) / 2, (p[1] + q[1]) / 2, "?")
    rows(c, (p[0] + q[0]) / 2, 0.85, ["your", "glass"])

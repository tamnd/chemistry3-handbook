"""B1, Chapter 14, index, Section 1 and summary: the map of the paths, three views of dough, the doors of the food, and the count of the carbon atoms."""

import math

import numpy as np
from _b1 import DNA, PROTEIN, page, tint
from _b1_14 import AMINO, FAT, HOT, PALE, RING, SUGAR, Frame, bar, metro, rows, say
from chb.figlib import FULL, figure

COLOURS = "real"
MAP = ("A map like that of a metro. The line of the sugar: glucose, glucose phosphate, three-carbon phosphate, pyruvate, acetyl-CoA. The line of the fat: fat, "
       "long acids, acetyl-CoA. The line of the amino acids goes to pyruvate, to acetyl-CoA and to ketoglutarate. ")
RINGS = ("From acetyl-CoA a way leads into a ring: oxaloacetate, citrate, ketoglutarate, succinate and back to oxaloacetate. ")
DOORS = ("CO2 leaves at three doors: from pyruvate to acetyl-CoA, from citrate to ketoglutarate, and from ketoglutarate to succinate.")


@figure("b1-14-opening-metro-map", size=(FULL, 3.4), kind="map", alt=MAP + RINGS + DOORS)
def opening(c):
    page(c, FULL, 3.4)
    metro(c)


@figure("b1-14-field-carbon-on-the-map", size=(FULL, 3.4), kind="map",
        alt="The map with the number of carbon atoms in each station: glucose 6, glucose phosphate 6, three-carbon phosphate 3, pyruvate 3, acetyl-CoA 2, a fat 51, "
            "its long acids 16, amino acids 2 to 5, oxaloacetate 4, citrate 6, ketoglutarate 5, succinate 4. " + DOORS)
def carbon(c):
    page(c, FULL, 3.4)
    assert 3 + 3 * 16 == 51 and 4 + 2 == 6
    metro(c, numbers=True, hot=True)


@figure("b1-14-check-follow-the-map", size=(FULL, 3.4), kind="map",
        alt="The same map in grey. Only the line of the fat, from fat to long acids to acetyl-CoA, has its colour.")
def follow(c):
    page(c, FULL, 3.4)
    metro(c, {"sugar": PALE, "amino": PALE, "ring": "#94A3B8"})


def coin(c, x, y, r=0.3):
    """The sign for a place where ATP pays."""
    c.circle((x, y), r, fill="#FDE68A", color="#92400E", width=1.3)
    say(c, x, y, "P")


def brake(c, x, y, s=0.26, colour=HOT):
    """The sign of a brake: a bar across the line."""
    c.segment((x, y - s), (x, y + s), color=colour, width=3.2)


@figure("b1-14-summary-paths", size=(FULL, 3.6), kind="map",
        alt="The map with four signs. Red dashed doors for CO2 at three places. A coin with the letter P on the way from glucose to glucose phosphate and on the way "
            "to the three-carbon phosphate. A loop from NADH back to empty NAD+ beside the way to pyruvate. A red bar, the brake, at the same two early steps "
            "of the sugar line. Under the map stands what each sign means.")
def summary(c):
    page(c, FULL, 3.6)
    metro(c, hot=True)
    for x in (2.35, 5.65):
        coin(c, x, 7.05)
        c.segment((x, 7.35), (x, 7.6), color="#92400E", width=1.0)
        brake(c, x + 0.42, 7.7)
    # the carrier: a loop under the line of the sugar
    u, v, r = 9.0, 7.62, 0.5
    c.path([(u + r * math.cos(math.radians(t)), v + r * math.sin(math.radians(t))) for t in range(-160, -14, 5)], color=DNA, width=1.4)
    c.arrow((u + r * math.cos(math.radians(-24)), v + r * math.sin(math.radians(-24))), (u + r * math.cos(math.radians(-8)), v + r * math.sin(math.radians(-8))), color=DNA, width=1.4)
    say(c, u - 0.62, v - 0.62, "NAD$^+$", DNA, "center")
    # the key, at the left below
    x, y, d = 0.5, 3.6, 0.72
    c.rounded_rect(0.1, 0.2, 4.5, 4.15, 0.12, color="light", width=0.8)
    c.segment((x - 0.2, y), (x + 0.3, y), color=HOT, width=1.5, dash="dashed")
    say(c, x + 0.6, y, "a door for CO$_2$", pos="right")
    coin(c, x + 0.05, y - d, 0.24)
    say(c, x + 0.6, y - d, "ATP pays for this step", pos="right")
    c.arrow((x - 0.2, y - 2 * d), (x + 0.32, y - 2 * d), color=DNA, width=1.4)
    say(c, x + 0.6, y - 2 * d, "the empty carrier", pos="right")
    say(c, x + 0.6, y - 2 * d - 0.42, "must come back", pos="right")
    brake(c, x + 0.05, y - 3 * d - 0.42, 0.22)
    say(c, x + 0.6, y - 3 * d - 0.42, "a brake", pos="right")


def bubble(c, x, y, r):
    c.circle((x, y), r, fill="#FBF3DF", color="#B08D57", width=0.8)


@figure("b1-14-three-views-dough", size=(FULL, 2.7), kind="three-views",
        alt="Three views of dough. What we see: a bowl with dough before and after, the second one higher and full of holes. The particles: an egg-shaped cell of yeast; "
            "one glucose goes in, two ethanol and two CO2 come out, and beside it lies a bubble. The symbols: C6H12O6 gives 2 C2H5OH and 2 CO2.")
def dough(c):
    page(c, FULL, 2.7)
    for x, t in ((2.0, "what we see"), (6.75, "the particles"), (11.4, "the symbols")):
        say(c, x, 6.45, t, "mutedtext")
    rng = np.random.default_rng(14)
    for x, h, name in ((1.0, 0.55, "before"), (3.05, 1.35, "one hour later")):
        w = 0.78
        top = [(x + w * math.cos(math.radians(t)), 3.1 + h * 0.25 + h * 0.75 * math.sin(math.radians(t))) for t in range(0, 181, 6)]
        body = [*top, (x - w * 0.62, 2.3), (x + w * 0.62, 2.3)]
        c.polygon(body, fill="#F3E3BF", color="#B08D57", width=1.0)
        if h > 1:
            for _ in range(200):
                px, py = x + rng.uniform(-0.6, 0.6), rng.uniform(2.45, 4.2)
                q = rng.uniform(0.05, 0.12)
                if (px - x) ** 2 / 0.4 + max(py - 3.4, 0) ** 2 / 0.75 < 0.8:
                    if all(math.hypot(px - a, py - b) > q + e + 0.05 for a, b, e in SEEN):
                        SEEN.append((px, py, q))
                        bubble(c, px, py, q)
        c.path([(x - 0.95, 3.35), (x - 0.62, 2.15), (x + 0.62, 2.15), (x + 0.95, 3.35)], color="ink", width=1.4)
        say(c, x, 1.65, name, "mutedtext")
    c.arrow((1.95, 4.75), (2.5, 4.75), color="mutedtext", width=1.0)
    for x in (4.35, 9.4):
        c.segment((x, 0.4), (x, 6.2), color="light", width=0.8)
    # the cell
    pts = [(6.6 + 1.15 * math.cos(t), 3.35 + 0.85 * math.sin(t)) for t in np.linspace(0, 2 * math.pi, 60, endpoint=False)]
    c.polygon(pts, fill=tint(PROTEIN, 0.88), color=PROTEIN, width=1.4)
    c.circle((7.85, 4.15), 0.36, fill=tint(PROTEIN, 0.88), color=PROTEIN, width=1.2)
    say(c, 6.6, 3.35, "yeast cell")
    c.arrow((5.05, 5.0), (5.85, 4.1), color=SUGAR, width=1.4)
    rows(c, 5.45, 5.4, ["one glucose"], SUGAR)
    c.arrow((5.85, 2.6), (5.2, 1.75), color="ink", width=1.4)
    rows(c, 5.35, 1.4, ["two ethanol"])
    c.arrow((7.35, 2.65), (7.9, 2.05), color="ink", width=1.4)
    bubble(c, 8.35, 1.55, 0.62)
    say(c, 8.35, 1.55, "2 CO$_2$")
    rows(c, 11.4, 3.5, ["C$_6$H$_{12}$O$_6$", "$\\downarrow$", "2 C$_2$H$_5$OH $+$ 2 CO$_2$"], step=0.75)


SEEN = []


def food(c, kind, x, y):
    """A small drawing: a piece of starch as a chain of rings, a fat as three tails, a protein as a folded thread."""
    if kind == "starch":
        for k in range(4):
            p = [(x + 0.46 * k + 0.2 * math.cos(math.radians(60 * j)), y + 0.12 * (-1) ** k + 0.2 * math.sin(math.radians(60 * j))) for j in range(6)]
            if k:
                c.segment((x + 0.46 * (k - 1) + 0.2, y - 0.12 * (-1) ** k), (x + 0.46 * k - 0.2, y + 0.12 * (-1) ** k), color=SUGAR, width=1.2)
            c.polygon(p, fill=tint(SUGAR, 0.8), color=SUGAR, width=1.1)
    elif kind == "fat":
        c.segment((x, y - 0.35), (x, y + 0.35), color=FAT, width=3.0)
        for j in (-1, 0, 1):
            c.path([(x + 0.24 * i, y + 0.33 * j + 0.06 * (-1) ** i) for i in range(8)], color=FAT, width=1.4)
    else:
        c.path([(x + 0.8 + (0.75 - 0.05 * t) * math.cos(1.25 * t) * 1.0, y + (0.42 - 0.02 * t) * math.sin(2.1 * t + 0.4)) for t in np.linspace(0, 9, 90)], color=AMINO, width=1.8)


@figure("b1-14-where-food-enters", size=(FULL, 3.2), kind="map",
        alt="Three rows. Sugar: starch is cut into glucose, and over pyruvate it reaches the acetyl group. Fat: it is cut into glycerol and long acids, and the acids reach "
            "the acetyl group in pieces of two carbon atoms. Protein: it is cut into amino acids, and they come in at pyruvate, at the acetyl group and in the ring.")
def doors(c):
    page(c, FULL, 3.2)
    ys = (6.9, 4.45, 1.6)
    for y, kind, name in zip(ys, ("starch", "fat", "protein"), ("starch", "fat", "protein")):
        food(c, kind, 0.4, y)
        say(c, 1.15, y - 0.75, name, "mutedtext")

    def stop(x, y, colour, word, below=False):
        c.circle((x, y), 0.2, fill="white", color=colour, width=2.2)
        rows(c, x, y + (-0.52 if below else 0.5), [word] if isinstance(word, str) else word)

    def way(pts, colour):
        c.path(pts, color=colour, width=4.0)

    ax, ay = 10.2, 4.45
    way([(2.3, ys[0]), (8.2, ys[0]), (8.2 + 1.0, ys[0]), (ax, ys[0] - 1.0), (ax, ay)], SUGAR)
    way([(2.3, ys[1]), (ax, ay)], FAT)
    way([(2.3, ys[2]), (4.4, ys[2]), (7.2, ys[2]), (12.0, ys[2])], AMINO)
    way([(6.3, ys[2]), (6.9, ys[2] + 0.6), (6.9, ys[0])], AMINO)
    way([(8.6, ys[2]), (9.4, ys[2] + 0.8), (9.4, ay - 0.75), (ax, ay)], AMINO)
    stop(4.4, ys[0], SUGAR, "glucose")
    stop(6.9, ys[0], SUGAR, "pyruvate")
    stop(4.4, ys[1], FAT, "long acids")
    stop(4.4, ys[2], AMINO, "amino acids")
    c.circle((ax, ay), 0.42, fill="white", color=RING, width=2.6)
    say(c, ax, ay, "2 C")
    rows(c, ax + 0.6, ay + 0.0, ["acetyl-CoA"], pos="right")
    c.circle((12.0, ys[2]), 0.75, fill="white", color=RING, width=4.0)
    say(c, 12.0, ys[2], "ring")
    c.arrow((ax + 0.45, ay - 0.45), (11.6, ys[2] + 0.85), color=RING, width=2.0)
    say(c, 5.65, ys[1] - 0.4, "in pieces of two", "mutedtext")


@figure("b1-14-down-and-up", size=(FULL, 3.1), kind="map",
        alt="Left: starch, fat and protein, with arrows that run together to a box in the middle. Right: arrows run apart from the box to amino acids, fats, sugar chains and "
            "bases. In the box stand five small molecules: glucose phosphate, pyruvate, acetyl-CoA, ketoglutarate and oxaloacetate.")
def both(c):
    page(c, FULL, 3.1)
    say(c, 1.9, 7.45, "take apart", "mutedtext")
    say(c, 11.6, 7.45, "build", "mutedtext")
    say(c, 6.73, 7.45, "a few small molecules", "mutedtext")
    c.rounded_rect(5.2, 1.0, 8.26, 6.9, 0.2, color=RING, width=1.4, fill="#F8FAFC")
    mid = (("glucose phosphate", 6.2), ("pyruvate", 5.1), ("acetyl-CoA", 4.0), ("ketoglutarate", 2.9), ("oxaloacetate", 1.8))
    for t, y in mid:
        say(c, 6.73, y, t)
    for t, y, colour, to in (("starch", 6.2, SUGAR, 5.6), ("fat", 4.0, FAT, 4.0), ("protein", 1.8, AMINO, 2.4)):
        c.rounded_rect(0.4, y - 0.4, 2.5, y + 0.4, 0.1, color=colour, width=1.2, fill=tint(colour, 0.88))
        say(c, 1.45, y, t)
        c.arrow((2.65, y), (5.05, to), color=colour, width=3.0)
    for t, y, colour, to in (("sugar chains", 6.4, SUGAR, 6.0), ("fats", 4.8, FAT, 4.6), ("amino acids", 3.2, AMINO, 3.4), ("bases", 1.6, DNA, 2.2)):
        c.rounded_rect(10.7, y - 0.4, 13.1, y + 0.4, 0.1, color=colour, width=1.2, fill=tint(colour, 0.88))
        say(c, 11.9, y, t)
        c.arrow((8.4, to), (10.55, y), color=colour, width=3.0)
    say(c, 3.85, 0.45, "sets energy free", "mutedtext")
    say(c, 9.6, 0.45, "uses energy", "mutedtext")


@figure("b1-14-when-does-it-leave", size=(FULL, 2.5), kind="graph",
        alt="Three small graphs of the part of the marked carbon that is still inside: at the start, after the first door, and after 1, 2, 3 and 4 rounds. Atoms 3 and 4: 100 percent, "
            "then 0. Atoms 2 and 5: 100, 100, 100, then 0 after the second round. Atoms 1 and 6: 100 percent until the second round, 50 after the third, 25 after the fourth.")
def leave(c):
    page(c, FULL, 2.5)
    parts = (("atoms 3 and 4", (100, 0, 0, 0, 0, 0)), ("atoms 2 and 5", (100, 100, 100, 0, 0, 0)), ("atoms 1 and 6", (100, 100, 100, 100, 50, 25)))
    for k, (name, v) in enumerate(parts):
        x0 = 1.25 + 4.15 * k
        at = Frame(c, (x0, 1.45, x0 + 3.6, 4.9), (0, 6), (0, 110), (), (0, 50, 100))
        for i, p in enumerate(v):
            a, b = at(i + 0.15, 0), at(i + 0.85, p)
            if p:
                bar(c, a[0], a[1], b[0] - a[0], b[1] - a[1], SUGAR, tint(SUGAR, 0.55))
                say(c, (a[0] + b[0]) / 2, b[1] + 0.22, f"{p}") if p < 100 else None
            say(c, (a[0] + b[0]) / 2, 1.15, "0D1234"[i])
        say(c, x0 + 1.8, 5.45, name)
    say(c, 0.1, 6.0, "still inside, in percent", "mutedtext", "right")
    say(c, 6.73, 0.45, "0: at the start. D: after the first door. 1 to 4: after so many rounds of the ring", "mutedtext")

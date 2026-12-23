"""I1, Chapter 9, section 9.2: how the find travelled, the glow, three forms of phosphorus and their ladder, matches."""

import itertools
import math
import random

import numpy as np
from _i1_09 import (
    FINE,
    HEAT,
    MARK,
    NUMBER,
    PAPER,
    STICK,
    UP,
    P,
    ball_cage,
    box,
    ce,
    model,
    page,
    pair,
    say,
    sheet,
    tint,
)
from chb.figlib import FULL, figure, photo, table
from chb.figlib import elements as el

COLOURS = "real"   # dark mode of the site keeps them

NINE = 0.9 * FULL
WAX, RED, BLACK = "#F3E9C6", "#A8322A", "#3F3F46"


def portrait(c, x, y, r, hair, wig=False, beard=False):
    """A small head, no likeness of a real person."""
    if wig:
        for q in (-1, 1):
            for i in range(4):
                c.circle((x + q * 0.95 * r, y + r * (0.55 - 0.5 * i)), 0.34 * r, fill=hair, color=None)
        c.circle((x, y + 0.5 * r), 0.98 * r, fill=hair, color=None)
    else:
        c.circle((x, y + 0.3 * r), 1.02 * r, fill=hair, color=None)
    c.circle((x, y), 0.82 * r, fill="#F1D3B8", color="#7C5A3A", width=0.7)
    if beard:
        c.path([(x - 0.62 * r, y - 0.35 * r), (x, y - 1.35 * r), (x + 0.62 * r, y - 0.35 * r), (x, y - 0.62 * r)], closed=True, fill=hair, color=None)
    for q in (-1, 1):
        c.circle((x + q * 0.28 * r, y + 0.08 * r), 0.055 * r + 0.012, fill="ink", color=None)
    c.arc((x, y - 0.18 * r), 0.22 * r, 215, 325, width=0.9)


@figure("i1-09-brand-1669", size=(FULL, 2.5), kind="story",
        alt="Five cards along an arrow of time. 1669 Hennig Brand in Hamburg, with a glowing flask. From him an arrow with 200 thalers to "
            "Johann Daniel Kraft, who shows it at courts. 1678 Johann Kunckel and 1680 Robert Boyle, each with a glowing flask of his own. "
            "1777 Antoine Lavoisier: an element.")
def brand(c):
    page(c, FULL, 2.5)
    w = 2.45
    people = (("1669", "Brand", "keeps a secret", "#8A8A8A", False, True), ("", "Kraft", "shows it", "#6B4423", True, False),
              ("1678", "Kunckel", "finds the way", "#4B3621", True, False), ("1680", "Boyle", "finds it too", "#A47148", True, False),
              ("1777", "Lavoisier", "an element", "#D6D3CC", True, False))
    c.arrow((0.1, 0.42), (13.35, 0.42), color="muted", width=1.4)
    for i, (year, name, words, hair, wig, beard) in enumerate(people):
        x = 0.1 + i * (w + 0.25)
        box(c, x, 1.15, x + w, 6.1, fill=PAPER)
        portrait(c, x + w / 2, 4.75, 0.62, hair, wig, beard)
        c.text((x + w / 2, 3.35), name, pos="center", gap=0, size="small")
        c.text((x + w / 2, 1.5), words, pos="center", gap=0, size=FINE)
        if i in (0, 2, 3):
            bottle(c, x + w / 2, 1.95, 0.52)
        elif i == 1:
            for q in (-1, 1):
                c.path([(x + w / 2 + q * 0.42 - 0.26, 2.05), (x + w / 2 + q * 0.42 - 0.26, 2.5), (x + w / 2 + q * 0.42 - 0.1, 2.3), (x + w / 2 + q * 0.42, 2.62),
                        (x + w / 2 + q * 0.42 + 0.1, 2.3), (x + w / 2 + q * 0.42 + 0.26, 2.5), (x + w / 2 + q * 0.42 + 0.26, 2.05)], closed=True, fill="#F5C518", width=0.7)
        else:
            c.rounded_rect(x + w / 2 - 0.34, 1.95, x + w / 2 + 0.34, 2.75, 0.06, fill=tint(P, 0.6), width=0.9)
            c.label((x + w / 2, 2.35), ce("P"), pos="center", gap=0)
        if year:
            c.point((x + w / 2, 0.42), r=2.2)
            c.label((x + w / 2, 0.42), year, pos="above", gap=5, size="small")
    c.path([(1.6, 6.1), (1.75, 6.32), (3.55, 6.32), (3.75, 6.1)], color=MARK, width=1.4, arrow="->")
    c.label((4.0, 6.28), r"200\ \text{thalers}", pos="right", gap=2, size=FINE, color=MARK)


def bottle(c, x, y, r):
    """A flask that glows."""
    for k, t in ((1.5, 0.12), (1.25, 0.25)):
        c.circle((x, y + 0.75 * r), k * 0.8 * r, fill=tint("#A3E635", t), color=None)
    c.path([(x - 0.14, y + 1.75 * r), (x - 0.14, y + 1.35 * r), (x - 0.6 * r, y + 0.95 * r), (x - 0.6 * r, y + 0.1), (x - 0.5 * r, y), (x + 0.5 * r, y),
            (x + 0.6 * r, y + 0.1), (x + 0.6 * r, y + 0.95 * r), (x + 0.14, y + 1.35 * r), (x + 0.14, y + 1.75 * r)], fill=tint("#A3E635", 0.45), width=0.9)


@figure("i1-09-what-glows", size=(FULL, 2.6), kind="particles",
        alt="On the left a waxy piece in the dark with a green glow in a thin layer over it. On the right the same edge at the scale of "
            "atoms: cages of four orange balls packed in the solid, two single cages above it, red pairs of oxygen that come down, and between "
            "them small molecules HPO and P2O2 that send out green rays.")
def glows(c):
    page(c, FULL, 2.6)
    box(c, 0.1, 0.1, 4.9, 6.5, fill="#1E293B")
    for r, col in ((1.75, "#2B4A3F"), (1.55, "#3F6B4C"), (1.35, "#6FA65A"), (1.17, "#A9D36B")):
        c.path([(2.5 + r * 1.12 * math.cos(math.radians(a)), 2.0 + r * math.sin(math.radians(a))) for a in range(-12, 193, 5)], closed=True, fill=col, color=None)
    c.path([(1.35, 1.35), (3.6, 1.3), (3.8, 2.0), (3.3, 2.75), (2.3, 2.95), (1.4, 2.5), (1.15, 1.9)], closed=True, fill=WAX, color="#8A7336", width=1.0)
    c.polygon([(0.12, 0.6), (4.88, 0.6), (4.88, 1.35), (0.12, 1.35)], fill="#475569", color=None)
    c.circle((3.35, 2.75), 0.22, color="white", width=1.4)
    c.path([(3.5, 2.92), (5.55, 6.3)], color="muted", width=0.8)
    c.path([(3.5, 2.6), (5.55, 0.3)], color="muted", width=0.8)
    box(c, 5.5, 0.1, 13.36, 6.5, fill="#F8FAFC")
    c.polygon([(5.52, 3.05), (13.34, 3.05), (13.34, 4.55), (5.52, 4.55)], fill=tint("#A3E635", 0.22), color=None)
    rng = random.Random(8)
    for j in range(2):
        for i in range(6 if j else 7):
            ball_cage(c, (6.08 + 1.12 * i + (0.55 if j else 0), 0.72 + 1.02 * j), 0.0033, rp=0.17, turn=rng.uniform(0, 90), tilt=rng.uniform(5, 40), stick=1.1)
    ball_cage(c, (6.45, 3.65), 0.0036, rp=0.19, turn=40, tilt=10, stick=1.1)
    ball_cage(c, (9.35, 2.95), 0.0036, rp=0.19, turn=70, tilt=25, stick=1.1)
    c.arrow((6.45, 2.35), (6.45, 3.1), color=UP, width=1.0)
    for x, y, t in ((7.1, 5.6, 20), (8.8, 5.95, -30), (10.6, 5.5, 50), (11.75, 6.0, 5), (12.75, 5.35, -45)):
        pair(c, (x, y), "O", r=0.17, d=0.4, turn=t, bonds=2, gap=0.08)
    c.arrow((8.8, 5.55), (9.1, 4.75), color="muted", width=0.9)
    c.arrow((10.55, 5.05), (10.6, 4.6), color="muted", width=0.9)
    a = (8.0, 3.85)
    for q, s, r in (((-0.42, -0.12), "H", 0.12), ((0.42, 0.1), "O", 0.16)):
        c.segment(a, (a[0] + q[0], a[1] + q[1]), color=STICK, width=1.4)
        el.atom(c, (a[0] + q[0], a[1] + q[1]), s, r=r, show="none")
    el.atom(c, a, "P", r=0.2, show="none")
    c.label((8.0, 3.35), ce("HPO"), pos="center", gap=0, size=FINE)
    b = (11.2, 3.95)
    pts = [(b[0] - 0.3, b[1] + 0.02), (b[0], b[1] + 0.26), (b[0] + 0.3, b[1] - 0.02), (b[0], b[1] - 0.26)]
    c.polygon(pts, color=STICK, width=1.4)
    for p, s, r in zip(pts, "POPO", (0.2, 0.16, 0.2, 0.16), strict=True):
        el.atom(c, p, s, r=r, show="none")
    c.label((11.2, 3.32), ce("P2O2"), pos="center", gap=0, size=FINE)
    for x, y, turns in ((8.0, 3.85, (55, 100)), (11.2, 3.95, (25, 60))):
        for t in turns:
            u = np.array([math.cos(math.radians(t)), math.sin(math.radians(t))])
            v = np.array([-u[1], u[0]])
            line = [np.array([x, y]) + (0.52 + 0.022 * i) * u + 0.055 * math.sin(i * 0.75) * v for i in range(38)]
            c.path(line, color="#4D7C0F", width=1.3, arrow="->")
    c.text((13.2, 6.2), "oxygen", pos="left", gap=0, size=FINE)
    c.text((13.2, 2.75), "solid", pos="left", gap=0, size=FINE)


@figure("i1-09-three-phosphoruses", size=(FULL, 2.6), kind="crystal",
        alt="Three pictures of phosphorus. White: separate cages of four orange balls. Red: opened cages, joined one to the next to a "
            "crooked chain. Black: a sheet of balls that goes up and down, where each ball has three neighbours.")
def three_forms(c):
    page(c, FULL, 2.6)
    w = 4.32
    for i, words in enumerate(("white", "red", "black")):
        x = 0.1 + (w + 0.15) * i
        box(c, x, 0.75, x + w, 6.5, fill=("#FBF7EC", "#FAEFEC", "#F1F2F4")[i])
        c.text((x + w / 2, 0.35), words, pos="center", gap=0)
    rng = random.Random(3)
    for j in range(3):
        for i in range(3):
            ball_cage(c, (0.95 + 1.3 * i, 1.75 + 1.75 * j), 0.0041, rp=0.2, turn=rng.uniform(0, 100), tilt=rng.uniform(0, 45), stick=1.5)
    x0 = 0.1 + w + 0.15
    path = [(0.62, 1.6, 10), (1.55, 2.45, 60), (2.75, 2.0, -20), (3.65, 2.95, 70), (2.95, 4.0, 160), (1.75, 3.8, 175), (0.75, 4.6, 120), (1.6, 5.6, 30), (2.85, 5.45, -10), (3.75, 4.95, -30)]
    rows = []
    for px, py, turn in path:                       # an opened cage: a ring of four with one stick across, tips to the neighbours
        t = math.radians(turn)
        u, v = np.array([math.cos(t), math.sin(t)]), np.array([-math.sin(t), math.cos(t)])
        m = np.array([x0 + px, py])
        rows.append([m - 0.42 * u, m + 0.3 * v, m + 0.42 * u, m - 0.3 * v])
    for q, r in itertools.pairwise(rows):
        c.segment(q[2], r[0], color=STICK, width=1.5)
    for q in rows:
        for a, b in ((0, 1), (1, 2), (2, 3), (3, 0), (1, 3)):
            c.segment(q[a], q[b], color=STICK, width=1.5)
        for p in q:
            c.circle(p, 0.19, fill=tint(RED, 0.35), color="ink", width=0.5)
    c.segment(rows[0][0], rows[0][0] + (-0.22, -0.18), color=STICK, width=1.5)
    c.segment(rows[-1][2], rows[-1][2] + (0.1, -0.3), color=STICK, width=1.5)
    x0 = 0.1 + 2 * (w + 0.15)
    pts, pairs = sheet(3, 3)
    middle = np.mean(pts, axis=0)
    model(c, (x0 + w / 2, 3.62), 0.0027, [(p - middle, "P", 0.15) for p in pts], pairs, turn=80, tilt=18, stick=1.5,
          colours=dict.fromkeys(range(len(pts)), "#5B6270"))


@figure("i1-09-faces-of-phosphorus-ladder", size=(NINE, 3.2), kind="energy-profile",
        alt="A ladder in kJ for one mole of phosphorus atoms. Black at minus 39.3, red at minus 17.6, white at 0, the vapour of cages at "
            "14.7, the vapour of pairs at 72.2, and, above a break, single atoms at 314.6.")
def ladder(c):
    page(c, NINE, 3.2)
    zero, k = 2.45, 0.0465
    x0, x1 = 1.7, 5.7
    rungs = ((HEAT["P(cr black)"], -39.3, "black", BLACK), (HEAT["P(cr red)"], -17.6, "red", RED), (0.0, 0, "white", "#C9A227"),
             (NUMBER["P4(g) per P"], 14.7, r"\text{vapour of }\mathrm{P_4}", P), (NUMBER["P2(g) per P"], 72.2, r"\text{vapour of }\mathrm{P_2}", P))
    y_top = 7.3
    c.arrow((0.3, 0.25), (0.3, 6.35), width=1.0)
    for d in (0, 0.14):
        c.segment((0.15, 6.42 + d), (0.45, 6.52 + d), width=1.0)
    c.segment((0.3, 6.68), (0.3, 7.8), width=1.0)
    for v, printed, words, colour in rungs:
        y = zero + k * v
        c.segment((x0, y), (x1, y), color=colour, width=3.0)
        c.label((x0 - 0.12, y), say(v, printed, 0 if printed == 0 else 1), pos="left", gap=0, size="small")
        if words.startswith("\\"):
            c.label((x1 + 0.2, y), words, pos="right", gap=0, size="small")
        else:
            c.text((x1 + 0.2, y), words, pos="right", gap=0, size="small")
    c.segment((x0, y_top), (x1, y_top), color=P, width=3.0)
    c.label((x0 - 0.12, y_top), say(NUMBER["P(g)"], 314.6, 1), pos="left", gap=0, size="small")
    c.text((x1 + 0.2, y_top), "single atoms", pos="right", gap=0, size="small")
    c.label((0.3, 7.95), r"\text{kJ/mol}", pos="right", gap=6, size=FINE)
    ball_cage(c, (10.3, zero + k * 14.7 + 0.45), 0.004, rp=0.18, turn=30, tilt=15, stick=1.2)
    pair(c, (10.3, zero + k * 72.2), "P", r=0.19, d=0.5, gap=0.08)
    el.atom(c, (10.3, y_top), "P", r=0.19, show="none")
    c.path([(8.1, zero - 0.05), (8.35, zero - 0.05), (8.35, zero - k * 39.3), (8.1, zero - k * 39.3)], color=MARK, width=1.0)
    c.text((8.5, zero - k * 19.6), "three solids", pos="right", gap=0, size=FINE, color=MARK)


@figure("i1-09-matchbox", size=(0.35 * FULL, 1.35), kind="photograph",
        alt="A photograph from close by: a white surface with a regular pattern of dark brown hexagons, each worn a little.")
def matchbox(c):
    photo.show(c, photo.read("photos/match-striking-strip"), 4.45, bar=False, credit=False)


@figure("i1-09-match-makers", size=(FULL, 2.5), kind="map",
        alt="A line of time from 1830 to 1930 with seven points: 1839 the first case is described, 1872 ban in Finland, 1874 ban in "
            "Denmark, 1888 strike in London, 1897 ban in France, 1906 convention of Berne, 1925 ban in China.")
def match_makers(c):
    page(c, FULL, 2.5)
    x0, k, y = 0.5, 0.1235, 3.1
    c.arrow((x0, y), (x0 + k * 102, y), width=1.6)
    for t in range(1830, 1931, 10):
        c.tick((x0 + k * (t - 1830), y), (0, 1))
    rows = ((1839, ("first case",), 1.2, "red", 0), (1872, ("Finland",), 1.0, "ban", -0.75), (1874, ("Denmark",), -1.1, "ban", 0.35),
            (1888, ("strike in", "London"), 1.55, "strike", 0), (1897, ("France",), -1.1, "ban", 0), (1906, ("convention", "of Berne"), 1.55, "ban", 0),
            (1925, ("China",), -1.1, "ban", 0))
    for year, words, up, kind, dx in rows:
        x = x0 + k * (year - 1830)
        colour = {"red": "#BE123C", "ban": MARK, "strike": "#B45309"}[kind]
        c.path([(x, y), (x, y + 0.55 * up), (x + dx, y + 0.8 * up)] if dx else [(x, y), (x, y + 0.8 * up)], color=colour, width=1.0)
        c.circle((x, y), 0.12, fill=colour, color="ink", width=0.6)
        s = 1 if up > 0 else -1
        for i, w in enumerate((str(year), *words) if s < 0 else (*reversed(words), str(year))):
            c.text((x + dx, y + 0.8 * up + s * (0.27 + 0.45 * i)), w, pos="center", gap=0, size="small" if w == str(year) else FINE, color=colour if w == str(year) else "ink")
    for i, (colour, words) in enumerate((("#BE123C", "illness"), ("#B45309", "strike"), (MARK, "ban of the white match"))):
        x = 0.6 + (0, 2.4, 4.6)[i]
        c.circle((x, 0.35), 0.12, fill=colour, color="ink", width=0.6)
        c.text((x + 0.25, 0.35), words, pos="right", gap=0, size=FINE)


@figure("i1-09-check-which-face", size=(NINE, 1.75), kind="drawing",
        alt="A table with three closed bottles, 1, 2 and 3. How it is kept: 1 dry, 2 under water, 3 dry. Conducts electric "
            "current: 1 no, 2 no, 3 yes. Gives off a vapour: 1 no, 2 yes, 3 no.")
def which_face(c):
    rows = [["dry", "under water", "dry"], ["no", "no", "yes"], ["no", "yes", "no"]]
    table.Table(c, rows, at=(0, 0), head=["1", "2", "3"], left=["kept", "conducts electric current", "gives off a vapour"], widths=[1.9, 2.4, 1.9])

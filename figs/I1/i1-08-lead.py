"""I1, Chapter 8, Section 6: two or four electrons, the ways of lead into a body, lead beside calcium, Patterson, and blood."""

import math

import numpy as np
from chb.figlib import FULL, figure, tint
from chb.figlib import elements as el
from chb.figlib import physics as ph

from _i1_08 import DOWN, MARK, NUMBER, UP, box, ce, page, rect, say, surveys

COLOURS = "real"   # dark mode of the site keeps them

LEAD = el.colour("Pb")
DUST = "#4B5563"
WATER = "#CFE6F2"


@figure("i1-08-two-or-four", size=(0.95 * FULL, 2.3), kind="energy-profile",
        alt="Three steps up on one scale, from the dioxide to the monoxide and half a molecule of oxygen. Germanium 339 kJ/mol, tin 295, "
            "lead only 58.")
def two_or_four(c):
    page(c, 0.95 * FULL, 2.3)
    k, low = 0.0118, 0.95
    for i, (s, printed) in enumerate((("Ge", 339), ("Sn", 295), ("Pb", 58))):
        x = 0.1 + 4.3 * i
        e = NUMBER[f"{s}O2 loses O"]
        c.segment((x, low), (x + 1.9, low), width=1.8)
        c.segment((x + 1.7, low + k * e), (x + 3.7, low + k * e), width=1.8)
        c.arrow((x + 1.8, low), (x + 1.8, low + k * e), color=UP, width=2.6)
        c.label((x + 1.8, low + 0.5 * k * e), say(e, printed), pos="left" if i < 2 else "above left", gap=7, color=UP)
        c.label((x + 0.95, low), ce(f"{s}O2"), pos="below", gap=5)
        c.label((x + 2.7, low + k * e), ce(f"{s}O") + r"+\tfrac12\," + ce("O2"), pos="above", gap=5)
    c.text((0.1, 5.4), "kJ/mol", pos="right", gap=0, size="footnotesize")


# ------------------------------------------------------------------------------------------------- the ways into a body
def flakes(c, places, r=0.045, color=DUST):
    for i, (x, y) in enumerate(places):
        s = r * (0.7 + 0.6 * ((i * 5) % 7) / 6)
        t = math.radians(37 * i)
        c.polygon([(x + s * math.cos(t + a), y + s * math.sin(t + a)) for a in (0, 1.9, 3.6)], fill=color, width=0.25)


def child(c, x, y, k=1.0):
    """A small figure from the front, with its feet at y."""
    skin, shirt = "#EBC9A8", "#8FB8B2"
    c.segment((x - 0.13 * k, y), (x - 0.13 * k, y + 0.5 * k), color="#4B5563", width=5 * k)
    c.segment((x + 0.13 * k, y), (x + 0.13 * k, y + 0.5 * k), color="#4B5563", width=5 * k)
    c.segment((x - 0.25 * k, y + 0.95 * k), (x - 0.48 * k, y + 0.55 * k), color=skin, width=4 * k)
    c.segment((x + 0.25 * k, y + 0.95 * k), (x + 0.48 * k, y + 0.55 * k), color=skin, width=4 * k)
    c.polygon([(x - 0.28 * k, y + 0.4 * k), (x + 0.28 * k, y + 0.4 * k), (x + 0.24 * k, y + 1.08 * k), (x - 0.24 * k, y + 1.08 * k)],
              fill=shirt, width=0.7)
    c.circle((x, y + 1.36 * k), 0.28 * k, fill=skin, width=0.7)


@figure("i1-08-lead-in-roman-and-modern", size=(FULL, 2.9), kind="story",
        alt="Four things in a row: a grey water pipe, a glazed jug, a wall with flaking paint, a car. Under them the words water, food, dust and air. "
            "Arrows go from the pipe to water, from the jug to food, from the paint to dust, and from the car to dust and to air. From the four words "
            "arrows go to a child.")
def ways_in(c):
    page(c, FULL, 2.9)
    xs = (1.6, 5.0, 8.4, 11.8)
    for x in xs:
        box(c, x - 1.5, 4.95, x + 1.5, 7.3)
    # a pipe with water
    x = xs[0]
    rect(c, x - 1.3, 5.9, x + 0.6, 6.6, fill=LEAD)
    rect(c, x - 1.3, 6.08, x + 0.6, 6.42, fill=WATER, width=0.5)
    c.polygon([(x + 0.6, 5.9), (x + 0.6, 6.6), (x + 0.95, 6.6), (x + 1.2, 6.35), (x + 1.2, 5.75), (x + 0.85, 5.75), (x + 0.85, 5.9)], fill=LEAD)
    c.path([(x + 1.02, 5.75), (x + 1.02, 5.15)], color="#7DB7D6", width=4)
    # a jug with a glaze
    x = xs[1]
    body = [(-0.35, 5.1), (0.35, 5.1), (0.62, 5.6), (0.55, 6.15), (0.28, 6.55), (0.33, 6.95), (-0.45, 6.95), (-0.28, 6.55), (-0.55, 6.15), (-0.62, 5.6)]
    c.polygon([(x + a, b) for a, b in body], fill="#B9783F", width=1.0)
    c.path([(x + 0.3, 6.75), (x + 0.85, 6.7), (x + 0.95, 6.2), (x + 0.6, 5.85)], width=2.6, color="#8A5527")
    c.path([(x - 0.4, 6.1), (x - 0.46, 5.7), (x - 0.3, 5.35)], width=2.0, color="#F0D5B8")
    # paint on a wall
    x = xs[2]
    rect(c, x - 1.2, 5.15, x + 1.2, 7.1, fill="#D9C9A8", width=0.6)
    c.polygon([(x - 1.2, 7.1), (x + 1.2, 7.1), (x + 1.2, 6.05), (x + 0.75, 5.9), (x + 0.55, 6.3), (x + 0.1, 6.15), (x - 0.15, 5.7), (x - 0.6, 5.85), (x - 0.8, 5.5), (x - 1.2, 5.6)],
              fill="#F4F6F8", width=0.8)
    for a, b, t in ((x + 0.35, 5.75, 20), (x + 0.9, 5.45, -30), (x - 0.35, 5.35, 50), (x + 0.15, 5.32, 0)):
        u, v = math.cos(math.radians(t)), math.sin(math.radians(t))
        c.polygon([(a - 0.13 * u, b - 0.13 * v), (a + 0.05 * v, b + 0.07 * u), (a + 0.13 * u, b + 0.13 * v), (a - 0.04 * v, b - 0.06 * u)], fill="#F4F6F8", width=0.6)
    # a car
    x = xs[3]
    c.polygon([(x - 0.95, 5.55), (x + 1.2, 5.55), (x + 1.2, 6.0), (x + 0.75, 6.1), (x + 0.45, 6.55), (x - 0.4, 6.55), (x - 0.75, 6.1), (x - 0.95, 6.05)], fill="#B45A4A", width=0.9)
    c.polygon([(x - 0.55, 6.12), (x - 0.32, 6.44), (x + 0.0, 6.44), (x + 0.0, 6.12)], fill="#E6EEF2", width=0.5)
    c.polygon([(x + 0.1, 6.12), (x + 0.1, 6.44), (x + 0.39, 6.44), (x + 0.6, 6.12)], fill="#E6EEF2", width=0.5)
    for a in (-0.45, 0.7):
        c.circle((x + a, 5.52), 0.23, fill="#2B2F36", width=0.6)
        c.circle((x + a, 5.52), 0.09, fill=LEAD, width=0.4)
    for a, b, r in ((-1.1, 5.72, 0.1), (-1.25, 5.92, 0.13), (-1.2, 6.25, 0.16)):
        c.circle((x + a, b), r, fill="#D5D8DD", color="#9AA1AB", width=0.5)
    for x, words in zip(xs, ("pipe", "glaze", "paint", "petrol"), strict=True):
        c.text((x, 4.62), words, pos="center", gap=0, size="footnotesize")
    media = [(x, 3.15) for x in xs]
    for (x, y), words in zip(media, ("water", "food", "dust", "air"), strict=True):
        box(c, x - 0.8, y - 0.3, x + 0.8, y + 0.3, fill="#FBF3E0")
        c.text((x, y), words, pos="center", gap=0, size="footnotesize")
    for x in xs:
        c.arrow((x, 4.35), (x, 3.5), color=DUST, width=1.6)
    c.arrow((xs[3] - 0.6, 4.35), (xs[2] + 0.7, 3.52), color=DUST, width=1.6)
    child(c, 6.7, 0.15, 1.15)
    for (x, _), (a, b) in zip(media, ((5.95, 1.0), (6.25, 2.1), (7.2, 2.1), (7.5, 1.0)), strict=True):
        c.arrow((x, 2.8), (a, b), color=DOWN, width=1.6)


# ----------------------------------------------------------------------------------------------------- lead and calcium
@figure("i1-08-why-the-body-takes-lead", size=(FULL, 2.65), kind="crystal",
        alt="Two square layers of ions at one scale. Left, calcium sulfide: from a calcium ion to the next sulfide ion 285 pm. "
            "Right, lead sulfide with the same pattern: 297 pm. The sulfide ions are equally large in both; the lead ion is a little larger than the "
            "calcium ion.")
def beside_calcium(c):
    page(c, FULL, 2.65)
    k, sulfide = 0.0041, 184
    for x0, s, edge, printed in ((0.55, "Ca", 569.5, 285), (7.55, "Pb", 593.6, 297)):
        d = edge / 2
        assert round(d) == printed or abs(d - printed) < 0.3
        for i in range(4):
            for j in range(4):
                metal = (i + j) % 2 == 0
                p = (x0 + k * (sulfide + i * d), 1.25 + k * (sulfide + j * d))
                r = k * (d - sulfide if metal else sulfide)
                el.atom(c, p, s if metal else "S", r=r * 0.995, show="none")
                if (i, j) in ((0, 0), (2, 0)):
                    c.label(p, r"\mathrm{%s^{2+}}" % s, pos="center", gap=0, size="footnotesize")
                if (i, j) in ((1, 0),):
                    c.label(p, r"\mathrm{S^{2-}}", pos="center", gap=0, size="footnotesize")
        a, b = x0 + k * sulfide, x0 + k * (sulfide + d)
        y = 0.95
        c.segment((a, 1.6), (a, y - 0.1), color="muted", width=0.6)
        c.segment((b, 1.2), (b, y - 0.1), color="muted", width=0.6)
        c.arrow((a, y), (b, y), both=True, width=0.9)
        c.label((b, y), rf"{printed}\ \mathrm{{pm}}", pos="right", gap=6, size="footnotesize")
        c.text((x0 + k * (sulfide + 1.5 * d), 0.3), "calcium sulfide" if s == "Ca" else "lead sulfide", pos="center", gap=0, size="footnotesize")


# ------------------------------------------------------------------------------------------------------- Patterson
def meteorite(c, x, y, k=1.0):
    pts = [(0.62, 0.1), (0.4, 0.42), (0.05, 0.5), (-0.35, 0.42), (-0.62, 0.12), (-0.55, -0.25), (-0.2, -0.42), (0.3, -0.4), (0.58, -0.2)]
    c.polygon([(x + k * a, y + k * b) for a, b in pts], fill="#6B625B", width=1.0)
    for a, b, r in ((-0.25, 0.1, 0.1), (0.2, 0.2, 0.07), (0.15, -0.15, 0.09), (-0.2, -0.22, 0.05), (0.4, -0.02, 0.05)):
        c.circle((x + k * a, y + k * b), k * r, fill="#A79C92", width=0.4)


@figure("i1-08-patterson-and-the-dust", size=(FULL, 2.5), kind="story",
        alt="Four fields. 1: a piece of a meteorite on a laboratory table, with grey specks of lead all around it. 2: the same piece in a closed room "
            "with clean air, no specks; 1956. 3: a snowy mountain and a sea, with many specks on the snow, some at the surface of the water and few far down. "
            "4: a snow crystal and a car, joined by a sign of equality: the same isotopes.")
def patterson(c):
    page(c, FULL, 2.5)
    w = 3.2
    names = ("too much lead", "a clean room", "sea and snow", "the same isotopes")
    for i, words in enumerate(names):
        x = 0.05 + i * (w + 0.18)
        box(c, x, 0.75, x + w, 6.2)
        c.label((x + 0.3, 5.85), rf"\mathbf{{{i + 1}}}", pos="center", gap=0)
        c.text((x + w / 2, 0.35), words, pos="center", gap=0, size="footnotesize")
        if i:
            c.arrow((x - 0.24, 3.5), (x + 0.12, 3.5), color=MARK, width=2.4)
    # 1 and 2: the piece on the table
    for i in (0, 1):
        x = 0.05 + i * (w + 0.18)
        rect(c, x + 0.3, 1.75, x + w - 0.3, 1.95, fill="#C9B48A", width=0.7)
        for a in (0.45, w - 0.6):
            rect(c, x + a, 0.95, x + a + 0.15, 1.75, fill="#C9B48A", width=0.6)
        meteorite(c, x + w / 2, 2.4, 0.95)
    rng = np.random.default_rng(3)
    flakes(c, [(0.3 + 2.7 * a, 2.05 + 3.4 * b) for a, b in rng.random((46, 2)) if not (0.24 < a < 0.76 and b < 0.32) and not (a < 0.15 and b > 0.9)], 0.075)
    x = 0.05 + w + 0.18
    c.path([(x + 0.45, 1.95), (x + 0.45, 4.3), (x + w - 0.45, 4.3), (x + w - 0.45, 1.95)], color=UP, width=2.0)
    for a in (1.0, 1.6, 2.2):
        c.arrow((x + a, 4.95), (x + a, 3.35), color=UP, width=1.3)
    c.text((x + 0.95, 5.3), "clean air", pos="right", gap=0, size="footnotesize", color=UP)
    # 3: mountain and sea
    x = 0.05 + 2 * (w + 0.18)
    c.polygon([(x + 1.5, 3.0), (x + 2.25, 5.3), (x + 2.6, 4.7), (x + 3.1, 4.2), (x + 3.1, 0.95), (x + 1.5, 0.95)], fill="#8A8F98", width=0.8)
    c.polygon([(x + 1.89, 4.2), (x + 2.25, 5.3), (x + 2.6, 4.7), (x + 3.1, 4.2), (x + 3.1, 3.85), (x + 2.75, 4.15), (x + 2.45, 3.9), (x + 2.15, 4.25)], fill="white", width=0.8)
    c.polygon([(x + 0.1, 3.0), (x + 1.5, 3.0), (x + 1.85, 2.0), (x + 2.1, 0.95), (x + 0.1, 0.95)], fill="#A9CFE3", width=0.8)
    flakes(c, [(x + a, b) for a, b in ((2.1, 4.45), (2.2, 4.75), (2.3, 4.45), (2.35, 4.95), (2.5, 4.6), (2.45, 4.2), (2.65, 4.35), (2.8, 4.3), (2.95, 4.15), (2.2, 5.0), (2.3, 4.2), (2.62, 4.52))], 0.075)
    flakes(c, [(x + a, b) for a, b in ((0.3, 2.85), (0.55, 2.75), (0.8, 2.88), (1.05, 2.76), (1.3, 2.85), (0.7, 2.55), (1.2, 2.5), (0.95, 1.5))], 0.075)
    # 4: snow and car
    x = 0.05 + 3 * (w + 0.18)
    at = (x + w / 2, 4.75)
    for t in range(0, 360, 60):
        u = np.array([math.cos(math.radians(t + 30)), math.sin(math.radians(t + 30))])
        c.segment(at, at + 0.72 * u, color="#5B8FB0", width=1.8)
        for side in (-40, 40):
            v = np.array([math.cos(math.radians(t + 30 + side)), math.sin(math.radians(t + 30 + side))])
            c.segment(at + 0.42 * u, at + 0.42 * u + 0.22 * v, color="#5B8FB0", width=1.4)
    c.label((x + w / 2, 3.35), r"=", pos="center", gap=0, size="Large")
    y, x = 1.55, x + w / 2 - 0.1
    c.polygon([(x - 0.95, y), (x + 1.15, y), (x + 1.15, y + 0.45), (x + 0.7, y + 0.55), (x + 0.4, y + 1.0), (x - 0.4, y + 1.0), (x - 0.72, y + 0.55), (x - 0.95, y + 0.5)], fill="#B45A4A", width=0.9)
    c.polygon([(x - 0.52, y + 0.57), (x - 0.32, y + 0.88), (x + 0.32, y + 0.88), (x + 0.53, y + 0.57)], fill="#E6EEF2", width=0.5)
    for a in (-0.45, 0.65):
        c.circle((x + a, y - 0.03), 0.23, fill="#2B2F36", width=0.6)
        c.circle((x + a, y - 0.03), 0.09, fill=LEAD, width=0.4)


# ----------------------------------------------------------------------------------------------------------- the blood
def blood(c, f, dots=0.075, dark="ink", pale=DOWN):
    """Both curves of the surveys, broken where more than three years lie between two surveys. Gives back the points."""
    rows = [((a + b) / 2, m, h) for a, b, m, h in surveys()]
    gaps = 0
    for col, colour, width in ((2, tint(pale, 0.35), 1.6), (1, dark, 2.0)):
        for p, q in zip(rows, rows[1:], strict=False):
            far = q[0] - p[0] > 3
            gaps += far
            c.segment(f(p[0], p[col]), f(q[0], q[col]), color=colour, width=width, dash="dashed" if far else "solid")
        for r in rows:
            c.circle(f(r[0], r[col]), dots, fill=colour, width=0.4)
    assert gaps == 4 or gaps == 6, gaps
    return rows


@figure("i1-08-lead-in-blood-over-time", size=(FULL, 2.8), kind="graph",
        alt="A graph of the lead in the blood of children in the United States in micrograms in a decilitre over the years 1976 to 2020. The median falls from 15 "
            "around 1978 to 3.5 around 1990 and to 0.6 around 2018. The 95th percentile falls from 29 to 12 and to 2.1. Both lines are broken between "
            "surveys that lie far apart.")
def blood_curve(c):
    page(c, FULL, 2.8)
    f = ph.Frame(c, (1974, 2022), (0, 30), box=(1.15, 0.85, 13.1, 6.45))
    f.axes("", "", "", "", xticks=(1980, 1990, 2000, 2010, 2020), yticks=(0, 5, 10, 15, 20, 25, 30), over=0.15)
    c.label((0.95, 6.8), r"\text{lead}\ (\mathrm{\mu g/dL})", pos="right", gap=0, size="footnotesize")
    c.text((13.1, 0.12), "year", pos="left", gap=0, size="footnotesize")
    rows = blood(c, f)
    c.text(f(1984.5, 22), "95 of 100 children lie under it", pos="right", gap=0, size="footnotesize", color=DOWN)
    c.text(f(1983.5, 6.3), "the child in the middle", pos="left", gap=0, size="footnotesize")
    for r, col, words, pos in ((rows[0], 1, "15", "below left"), (rows[0], 2, "29", "right"), (rows[-1], 1, "0.6", "below"), (rows[-1], 2, "2.1", "above")):
        assert abs(r[col] - float(words)) < 1e-9
        if words != "0.6":
            c.label(f(r[0], r[col]), words, pos=pos, gap=5, size="footnotesize")


@figure("i1-08-check-old-paint", size=(0.95 * FULL, 2.3), kind="drawing",
        alt="A window frame with cracked paint and flakes on the sill. Beside it five numbered proposals: 1 sanding, 2 a test by a certified inspector, "
            "3 no crumbs, so no lead, 4 the bed of the child farther away, 5 a trained firm.")
def old_paint(c):
    page(c, 0.95 * FULL, 2.3)
    paint, wood = "#F1EEE4", "#B08A5B"
    rect(c, 0.3, 1.0, 4.3, 5.7, fill=paint, width=1.2)
    for a in (0.7, 2.45):
        for b in (1.4, 3.5):
            rect(c, a, b, a + 1.45, b + 1.8, fill="#D8E8EF", width=0.8)
    rect(c, 0.05, 0.6, 4.55, 1.0, fill=paint, width=1.2)
    for pts in ([(0.3, 2.2), (0.55, 2.35), (0.5, 2.75), (0.62, 3.05), (0.3, 3.2)], [(2.2, 1.0), (2.4, 1.0), (2.42, 1.5), (2.3, 1.8), (2.18, 1.4)],
                [(3.95, 4.1), (4.3, 4.0), (4.3, 4.8), (4.05, 4.6)], [(1.0, 1.0), (1.8, 1.0), (1.6, 1.25), (1.2, 1.2)], [(2.0, 5.7), (2.2, 5.45), (2.7, 5.5), (2.8, 5.7)]):
        c.polygon(pts, fill=wood, width=0.7)
    for pts in ([(3.1, 1.0), (3.3, 1.3), (3.6, 1.28)], [(0.45, 4.0), (0.6, 4.35), (0.42, 4.6), (0.58, 5.0)], [(2.25, 2.4), (2.38, 2.8), (2.24, 3.1)]):
        c.path(pts, width=0.7)
    for i, (a, b) in enumerate(((0.8, 1.06), (1.35, 1.07), (2.3, 1.06), (3.0, 1.07), (2.7, 0.15), (3.5, 0.12), (1.2, 0.14), (4.3, 0.16))):
        s = 0.12
        c.polygon([(a - s, b - 0.05), (a - 0.03, b + 0.06), (a + s, b + 0.02 * (i % 3)), (a + 0.04, b - 0.05)], fill=paint, width=0.6)
    lines = ("sanding", "a test by a certified inspector", "no crumbs, so no lead", "the bed of the child farther away", "a trained firm")
    for i, words in enumerate(lines):
        y = 5.35 - 1.08 * i
        c.circle((5.6, y), 0.3, fill="#F4F6F8", color=MARK, width=1.2)
        c.label((5.6, y), str(i + 1), pos="center", gap=0, size="footnotesize")
        c.text((6.15, y), words, pos="right", gap=0)



"""I2, Chapter 13, Section 1: the ink. fig:wrk-opening, fig:wrk-three-views, fig:wrk-air, fig:wrk-gallate-gives, fig:wrk-damage, fig:wrk-codex.
The photographs are real; the ink and the paper of the drawings are drawn colours."""

import math

from _i2 import STRUT, cross, page, shelves
from _i2_13 import PHOTON
from _i2_13_draw import EDGE, FIBRE, INK, IRON2, IRON3, LIGAND, OXYGEN, PAPER, SHORE, arrow, disc, gall, panel, wave

from chb.figlib import FULL, boxes, figure, photo, tint

COLOURS = "real"
OVER = 3                                # the layer over a photograph


@figure("i2-13-opening-a-word-gets-darker", size=(FULL, 2.25), aspect="auto", kind="photograph",
        alt="Four photographs of the same word on brown paper. At once the letters are thin, wet and hardly darker than the paper. After 8 and 40 seconds "
            "they are darker. After 3 minutes they are dry and nearly black.")
def opening(c):
    page(c, FULL, 2.25)
    wide = 6.45
    for k, (name, words) in enumerate((("0s", "at once"), ("8s", "after 8 seconds"), ("40s", "after 40 seconds"), ("3min", "after 3 minutes"))):
        p = photo.read("photos/iron-gall-ink-word-" + name)
        x, y = 0.2 + 6.6 * (k % 2), 5.6 - 2.8 * (k // 2)
        photo.show(c, p, wide, at=(x, y), bar=False, credit=False)
        c.text((x + wide / 2, y - wide * p.height / p.width - 0.27), STRUT + words, gap=0)


@figure("i2-13-three-views-of-ink", size=(FULL, 2.3), aspect="auto", kind="three-views",
        alt="Three panels. Left: a dark line of ink on paper. Middle: an iron ion with the charge 3+ between two flat rings that hold it with two oxygen "
            "atoms each, and two more places with a question mark. Right: a wave of light, and an arrow for an electron from the ligand to the iron.")
def views(c):
    page(c, FULL, 2.3)
    for x, t in ((2.15, "(a) what you see"), (6.75, "(b) what is in it"), (11.3, "(c) what light does")):
        c.text((x, 5.5), STRUT + t, gap=0)
    c.rounded_rect(0.35, 1.1, 3.95, 4.95, 0.05, fill=PAPER, color=FIBRE, width=0.9)
    pts = [(0.75 + 2.8 * t, 3.0 + 0.75 * math.sin(2 * math.pi * 2.6 * t) * (1 - 0.25 * t)) for t in (k / 120 for k in range(121))]
    c.path(pts, color=INK, width=4.5)
    c.text((2.15, 0.6), STRUT + "a line of ink, drawn", gap=0, color="mutedtext")
    o = (6.75, 3.05)
    for way in (0, 180):
        hands, _ = gall(c, o, 0.78, way, s=0.45)
        for h in hands:
            c.segment(o, h, color="ink", width=1.2)
        gall(c, o, 0.78, way, s=0.45)
    for up in (1, -1):
        p = (o[0], o[1] + 1.2 * up)
        c.segment(o, (p[0], p[1] - 0.24 * up), color=EDGE, width=1.0, dash="dotted")
        c.circle(p, 0.24, fill="white", color=EDGE, width=1.0, dash="dotted")
        c.text(p, STRUT + "?", gap=0)
    disc(c, o, "Fe^{3+}", 0.42)
    c.text((6.75, 0.6), STRUT + "iron(III) in oxygen", gap=0, color="mutedtext")
    o = (12.5, 2.4)
    hands, ring = gall(c, o, 0.78, 180, s=0.45)
    for h in hands:
        c.segment(o, h, color="ink", width=1.2)
    gall(c, o, 0.78, 180, s=0.45)
    disc(c, o, "Fe^{3+}", 0.42)
    wave(c, (9.4, 4.75), (10.7, 3.25), "#CA8A04", n=4)
    c.path([(11.0 + 1.2 * t, 2.95 + 2.6 * t * (1 - t)) for t in (k / 20 for k in range(19))], color=IRON3, width=1.6)
    c.arrow((12.05, 3.25), (12.28, 2.85), color=IRON3, width=1.6)
    c.text((12.0, 4.0), STRUT + "an electron", gap=0, color=IRON3)
    c.text((11.3, 0.6), STRUT + "from ligand to iron", gap=0, color="mutedtext")


def fibres(c, x0, x1, ys, waves):
    for k, y in enumerate(ys):
        pts = [(x0 + (x1 - x0) * t, y + 0.16 * math.sin(waves * t + 1.7 * k)) for t in (j / 40 for j in range(41))]
        c.path(pts, color=FIBRE, width=6.5)


@figure("i2-13-air-takes-an-electron", size=(FULL, 2.6), aspect="auto", kind="particles",
        alt="Two panels with threads of paper. Left, wet: six iron ions 2 plus and six flat ligands move in a film of water, and three oxygen molecules are "
            "above. Right: six iron ions 3 plus, dark, each with two ligands' hands, stay between the threads.")
def air(c):
    page(c, FULL, 2.6)
    ys = (1.25, 2.35, 3.45)
    for x0, title in ((0.2, "the first seconds"), (7.3, "minutes later")):
        c.text((x0 + 2.95, 6.25), STRUT + rf"\textbf{{{title}}}", gap=0)
        c.rounded_rect(x0, 0.75, x0 + 5.95, 5.9, 0.12, fill="white", color=SHORE, width=0.9)
        c.rounded_rect(x0 + 0.05, 0.8, x0 + 5.9, 4.2 if x0 < 1 else 0.85, 0.05, fill="#E6F3F7" if x0 < 1 else "white", color=None, width=0)
        fibres(c, x0 + 0.12, x0 + 5.83, ys, 9.0)
    for k in range(3):
        for x0 in (0.2, 7.3):
            a = (x0 + 1.2 + 1.7 * k, 5.1 + 0.22 * (k % 2))
            for d in (-0.17, 0.17):
                c.circle((a[0] + d, a[1]), 0.19, fill=tint(OXYGEN, 0.7), color=OXYGEN, width=0.9)
    c.text((5.6, 5.35), STRUT + "air", gap=0, color="mutedtext")
    c.text((12.7, 5.35), STRUT + "air", gap=0, color="mutedtext")
    iron = ((0.9, 1.85), (2.1, 2.9), (3.0, 1.75), (4.4, 2.85), (5.5, 1.85), (0.95, 3.95 - 1.0))
    ring = ((1.5, 1.8), (1.45, 2.95), (3.1, 2.95), (3.75, 1.8), (4.85, 1.8), (5.45, 2.9))
    for p in iron:
        disc(c, p, "2+", 0.25, fill=tint(IRON2, 0.75), hue=IRON2, size="scriptsize")
    for p in ring:
        gall(c, (p[0] - 0.4, p[1]), 0.12, 0, s=0.2, r=0.08, letters=False, rest=False)
    for k, (x, y) in enumerate(((8.15, 1.8), (9.95, 1.8), (11.75, 1.8), (8.75, 2.9), (10.55, 2.9), (12.3, 2.9))):
        c.circle((x, y), 0.44, fill=tint(INK, 0.55), color=None, width=0)
        gall(c, (x, y), 0.36, 0, s=0.2, r=0.08, letters=False, rest=False)
        disc(c, (x, y), "3+", 0.25, fill=tint(IRON3, 0.75), hue=IRON3, size="scriptsize")
    arrow(c, 6.3, 7.15, 3.4)
    c.text((3.15, 0.35), STRUT + "iron(II) moves with the water", gap=0, color=IRON2)
    c.text((10.25, 0.35), STRUT + "iron(III) stays with its ligands", gap=0, color=IRON3)


@figure("i2-13-gallate-gives-charge", size=(FULL, 2.7), aspect="auto", kind="orbital",
        alt="Left: five boxes of iron(III) in two shelves with one arrow up in each. A jump from the lower to the upper shelf is crossed out, since a spin "
            "would have to turn. Right: a shelf of the ligand with a pair, and an arrow of 214 kJ/mol to the boxes of the iron.")
def gives(c):
    page(c, FULL, 2.7)
    height = PHOTON / 560
    assert round(height) == 214
    panel(c, 0.15, 0.7, 6.0, 6.1)
    panel(c, 6.3, 0.7, 13.3, 6.1)
    c.text((3.1, 6.45), STRUT + r"\textbf{with water}", gap=0)
    c.text((9.8, 6.45), STRUT + r"\textbf{with the gall substance}", gap=0)
    shelves(c, 3.1, 2.6, 1.6, 5, "high")
    c.arrow((4.45, 2.75), (4.45, 4.15), color="ink", width=1.4)
    cross(c, 4.45, 3.4, 0.2)
    c.text((3.1, 1.5), STRUT + "every jump would have", gap=0)
    c.text((3.1, 1.05), STRUT + "to turn a spin: hardly any colour", gap=0)
    scale = 2.4 / height                                     # cm for 1 kJ/mol
    low = 1.85
    shelves(c, 11.5, low + scale * height, 1.0, 5, "high")
    for k in range(2):
        a = 7.15 + 0.76 * k
        c.segment((a, low), (a + 0.62, low), color=LIGAND, width=2.2)
        boxes.spin(c, a + 0.31, low + 0.25, "ud", height=0.62)
    c.text((7.85, 1.15), STRUT + "ligand, full", gap=0, color=LIGAND)
    c.text((11.5, 1.15), STRUT + "room for one more", gap=0, color=IRON3)
    top = low + scale * height
    c.segment((8.75, top), (9.72, top), color="mutedtext", width=0.8, dash="dashed")
    c.arrow((8.95, low), (8.95, top), color=IRON3, width=2.0)
    c.label((8.85, low + 1.5), r"214\ \mathrm{kJ/mol}", pos="left", gap=0)
    c.text((6.45, 5.75), STRUT + "light lifts an electron over", pos="right", gap=0, color="mutedtext")


@figure("i2-13-ink-eats-paper", size=(FULL, 2.75), aspect="auto", kind="photograph",
        alt="A photograph of a thick old book that two gloved hands hold open. A wide band on both pages is dark brown and cracked, and in its middle there "
            "is a hole through which one sees the next thing behind.")
def eats(c):
    page(c, FULL, 2.75)
    p = photo.read("photos/iron-gall-ink-damage")
    wide = 8.7
    high = wide * p.height / p.width
    photo.show(c, p, wide, at=(0.2, 6.8), bar=False, credit=False)
    at = lambda u, v: (0.2 + wide * u, 6.8 - high * v)
    for y, (u, v), first, second in ((5.6, (0.625, 0.27), "dark brown and cracked:", "here stood much ink"),
                                     (3.7, (0.56, 0.475), "a hole: the paper", "has fallen out"),
                                     (1.8, (0.55, 0.88), "hardly any ink here,", "and the paper is whole")):
        c.segment((9.2, y), at(u, v), color="white", width=2.6, layer=OVER)
        c.segment((9.2, y), at(u, v), color="ink", width=0.9, layer=OVER)
        c.circle(at(u, v), 0.07, fill="white", color="ink", width=0.9, layer=OVER)
        c.text((9.3, y + 0.2), STRUT + first, pos="right", gap=0)
        c.text((9.3, y - 0.25), STRUT + second, pos="right", gap=0)


@figure("i2-13-a-page-of-sixteen-centuries", size=(FULL, 2.7), aspect="auto", kind="photograph",
        alt="A photograph of a whole page of light parchment with four narrow columns of Greek capital letters in brown ink, without spaces between the "
            "words. The letters are clear to the last line.")
def codex(c):
    page(c, FULL, 2.7)
    p = photo.read("photos/codex-sinaiticus-page")
    wide = 6.75
    high = wide * p.height / p.width
    photo.show(c, p, wide, at=(0.4, 6.7), bar=False, credit=False)
    at = lambda u, v: (0.4 + wide * u, 6.7 - high * v)
    for y, (u, v), first, second in ((5.5, (0.93, 0.17), "brown ink: thought to be", "iron with gall substances"),
                                     (3.5, (0.97, 0.55), "parchment: skin,", "no cellulose"),
                                     (1.5, (0.85, 0.88), "after 1600 years clear", "to the last line")):
        c.segment((7.6, y), at(u, v), color="ink", width=0.9, layer=OVER)
        c.circle(at(u, v), 0.07, fill="white", color="ink", width=0.9, layer=OVER)
        c.text((7.75, y + 0.2), STRUT + first, pos="right", gap=0)
        c.text((7.75, y - 0.25), STRUT + second, pos="right", gap=0)

"""I3, Chapter 5, hydrogen on a metal. fig:mca-hydride, fig:mca-nine, fig:mca-shift, fig:mca-acid-base, fig:mca-whole-or-split, fig:mca-gives, fig:mca-ruler,
fig:mca-check-sort."""

import math

from _i3 import CARBON, DISC, EDGE, GIFT, HYDROGEN, METAL, OTHER, bold, page, panel, say
from _i3_03 import d_between, lobe
from _i3_alkyl import at, hydrogen, line, metal
from _i3_complex import Mol, draw, seen

from chb.figlib import FULL, figure, tint

COLOURS = "real"

# COD record 4343805, neutrons, 1969: ways from manganese in pm
MANGANESE = {"H": ((-54.2, -65.5, 135.5),), "C": ((58.6, 73.1, -156.4), (-110.8, 136.9, 51.4), (132.2, 66.9, 109.4), (91.9, -159.8, -9.7), (-147.3, -88.8, -78.1)),
             "O": ((91.5, 121.7, -254.5), (-179.6, 219.5, 88.6), (209.4, 109.2, 180.2), (146.7, -259.7, -13.7), (-235.7, -144.3, -113.3))}
# COD record 1520899, one of the two ions, neutrons: ways from rhenium in pm
RHENIUM = ((167.9, 0, 0), (-83.9, 145.4, 0), (-83.9, -145.4, 0), (-123.6, 0, 115.3), (-123.6, 0, -115.3), (61.8, 107.1, 115.3), (61.8, -107.1, 115.3),
           (61.8, 107.1, -115.3), (61.8, -107.1, -115.3))
# bond to atoms in kJ/mol, pKa in acetonitrile
TABLE = (("CpCr(CO)_3H", 257, 13.3), ("CpMo(CO)_3H", 290, 13.9), ("CpW(CO)_3H", 303, 16.1), ("HMn(CO)_5", 285, 14.1), ("HRe(CO)_5", 313, 21.1), ("H_2Fe(CO)_4", 283, 11.4),
         ("CpFe(CO)_2H", 239, 19.4), ("CpRu(CO)_2H", 272, 20.2), ("HCo(CO)_4", 278, 8.3))


def upright():
    """The manganese compound with hydrogen up."""
    u = MANGANESE["H"][0]
    n = math.sqrt(sum(a * a for a in u))
    z = tuple(a / n for a in u)
    q = MANGANESE["C"][1]
    d = sum(a * b for a, b in zip(q, z, strict=True))
    y = tuple(a - d * b for a, b in zip(q, z, strict=True))
    n = math.sqrt(sum(a * a for a in y))
    y = tuple(a / n for a in y)
    x = (y[1] * z[2] - y[2] * z[1], y[2] * z[0] - y[0] * z[2], y[0] * z[1] - y[1] * z[0])
    put = lambda p: tuple(sum(a * b for a, b in zip(p, w, strict=True)) / 100 for w in (x, y, z))
    m = Mol().atom("Mn", (0, 0, 0)).atom("H", put(u), 0)
    for a, b in zip(MANGANESE["C"], MANGANESE["O"], strict=True):
        m.atom("C", put(a), 0)
        m.atom("O", put(b), len(m.atoms) - 1)
    return m


@figure("i3-05-hydride-in-space", size=(FULL, 2.9), aspect="auto", kind="molecule-3d",
        alt="A ball model of a manganese atom with a hydrogen atom on top and five carbon monoxide: one below and four round the middle, bent a little up toward the hydrogen. "
            "Beside it a ruler: Mn to H 160 pm, Mn to C 182 to 189 pm.")
def hydride(c):
    page(c, FULL, 2.9)
    m = upright()
    spots = draw(c, (3.6, 3.85), m, 24, 12, 0.88, letters=("H", "C", "O"))
    assert abs(math.dist(m.atoms[0][1], m.atoms[1][1]) - 1.600) < 0.001 and spots[1][1] > spots[0][1]
    say(c, 4.55, 5.75, "160.0 pm", pos="right", size="small", color=HYDROGEN)
    say(c, 8.1, 6.6, bold("a neighbour like the others"), pos="right")
    k = 4.6 / 200
    for y, v, w, hue, name in ((5.4, 160, "160 pm", HYDROGEN, "H"), (4.1, 189, "182 to 189 pm", CARBON, "C")):
        c.segment((8.5, y), (8.5 + k * v, y), color=hue, width=3.0)
        c.circle((8.5, y), 0.3, fill=DISC, color=EDGE, width=1.1)
        c.label((8.5, y), r"\mathrm{Mn}", pos="center", gap=0, size="footnotesize")
        c.circle((8.5 + k * v, y), 0.23, fill=tint(hue, 0.65), color=hue, width=1.1)
        c.label((8.5 + k * v, y), rf"\mathrm{{{name}}}", pos="center", gap=0, size="footnotesize")
        say(c, 8.5 + k * v / 2, y + 0.32, w, size="small")
    say(c, 8.1, 2.8, "Count: $7 + 1 + 10 = 18$", pos="right")
    say(c, 8.1, 1.9, "X-rays see electrons: they show a gap.", pos="right", size="small")
    say(c, 8.1, 1.4, "Neutrons see nuclei: they show the atom.", pos="right", size="small")


@figure("i3-05-nine-hydrogens", size=(0.9 * FULL, 2.6), aspect="auto", kind="molecule-3d",
        alt="A rhenium atom with nine hydrogen atoms. Six, filled, are the corners of an upright prism with triangles above and below; three, open, stand in front of its three sides "
            "at the height of the metal.")
def nine(c):
    w = 0.9 * FULL
    page(c, w, 2.6)
    m = Mol().atom("Re", (0, 0, 0))
    for p in RHENIUM:
        m.atom("H", tuple(a / 100 for a in p), 0)
    for i, (o, turn, tilt, words) in enumerate((((3.0, 3.45), 100, 14, "from the side"), ((8.6, 3.45), 90, 90, "from above"))):
        s = 1.2
        flat = [seen(p, turn, tilt) for _, p in m.atoms]
        spots = [(o[0] + s * p[0], o[1] + s * p[1]) for p in flat]
        assert len(spots) == 10
        edges = [(4, 6), (6, 7), (7, 4), (5, 8), (8, 9), (9, 5)] + ([(4, 5), (6, 8), (7, 9)] if i == 0 else [])
        if i == 0:
            draw(c, o, m, turn, tilt, s, letters=("H",))
        else:
            for k in (1, 2, 3):
                line(c, o, spots[k])
            metal(c, o, "Re", r=0.7)
            for k in (4, 6, 7):
                line(c, o, spots[k])
            c.circle(o, 0.36, fill=DISC, color=None)
            c.label(o, r"\mathrm{Re}", pos="center", gap=0, size="small")
        for a, b in edges:
            p, q = spots[a], spots[b]
            d = math.dist(p, q)
            if d > 1.1:
                e = 0.5 / d
                c.segment((p[0] + e * (q[0] - p[0]), p[1] + e * (q[1] - p[1])), (q[0] + e * (p[0] - q[0]), q[1] + e * (p[1] - q[1])), color=OTHER, width=1.0, dash="dashed")
        if i:
            for k in range(1, 10):
                c.circle(spots[k], 0.5, fill=tint(HYDROGEN, 0.62), color=HYDROGEN, width=1.0)
                c.label(spots[k], r"\mathrm{H}", pos="center", gap=0, size="scriptsize")
        say(c, o[0], 6.2, bold(words))
    say(c, 1.27 * w, 0.75, "Dashed: the prism of six. The other three stand in front of its sides.", size="small")


@figure("i3-05-strange-shift", size=(FULL, 2.45), aspect="auto", kind="spectrum",
        alt="A scale of the proton shift in ppm from 15 on the left to minus 55 on the right. A field from 12 to 0 has the words on carbon. A field from minus 5 to minus 25 has the "
            "words on a metal, mostly. A mark stands at minus 50.5, the furthest on this side, and an arrow points left to plus 150.")
def shift(c):
    page(c, FULL, 2.45)
    x = lambda p: 1.0 + (15 - p) * 11.6 / 70
    y = 1.75
    for a, b, hue, words in ((12, 0, CARBON, "on carbon"), (-5, -25, HYDROGEN, "on a metal, mostly")):
        c.polygon([(x(a), y), (x(b), y), (x(b), y + 1.7), (x(a), y + 1.7)], fill=tint(hue, 0.75), color=hue, width=0.9)
        say(c, (x(a) + x(b)) / 2, y + 2.05, words)
    c.segment((x(16), y), (x(-55), y), color="ink", width=1.1)
    for p in range(10, -51, -10):
        c.segment((x(p), y), (x(p), y - 0.12), color="ink", width=1.0)
        say(c, x(p), y - 0.42, f"${p}$", size="small")
    say(c, x(-20), y - 1.0, "shift of the proton line in ppm", size="small")
    c.segment((x(0), y), (x(0), 5.0), color=EDGE, width=1.0, dash="dashed")
    say(c, x(0), 5.3, "zero", size="small")
    c.segment((x(-50.5), y), (x(-50.5), y + 1.7), color=HYDROGEN, width=2.4)
    say(c, x(-50.5) - 0.1, y + 2.45, "the far end:", size="small")
    say(c, x(-50.5) - 0.1, y + 2.05, "$-50.5$", size="small")
    c.arrow((x(13.6), 4.75), (x(16.5), 4.75), color=HYDROGEN, width=1.3)
    say(c, 0.15, 5.25, "one at $+150$", pos="right", size="small")
    say(c, x(-36), 5.0, "Nothing else comes on this side.", size="small", color="mutedtext")


@figure("i3-05-acid-hydride-base-hydride", size=(FULL, 3.3), aspect="auto", kind="drawing",
        alt="Above two pictures: the hydrogen of a metal with four carbon monoxide leaves as a proton; the hydrogen of a metal M that is poor in electrons goes away "
            "with the pair. Below a table of nine hydrides with the bond energy, 239 to 313 kJ/mol, and the pKa, 8.3 to 21.1, the acids first.")
def acid(c):
    page(c, FULL, 3.3)
    panel(c, 0.05, 0.05, 5.0, 8.3)
    for y0, title, m, away, words in ((6.3, "leaves as a proton", "Co", r"\mathrm{H^+}", ("The pair stays with the metal,", "and four CO draw on it.")),
                                      (2.35, "leaves with the pair", "M", r"\mathrm{H^-}", ("The metal is poor in electrons", "and rich in empty clouds."))):
        say(c, 2.52, y0 + 1.5, bold(title))
        o = (1.1, y0 + 0.4)
        line(c, o, at(o, 0.9, 0))
        metal(c, o, m)
        hydrogen(c, at(o, 0.9, 0), True, 0.22, "small")
        c.arrow(at(o, 1.3, 0), at(o, 2.3, 0), color="ink", width=1.4)
        c.label(at(o, 2.75, 0), away, pos="center", gap=0, color=HYDROGEN)
        for n in range(2):
            say(c, 2.52, y0 - 0.5 - 0.45 * n, words[n], size="small")
    c.segment((0.4, 4.35), (4.65, 4.35), color="light", width=0.9)
    x = (5.35, 8.55, 11.05)
    say(c, x[0], 7.95, bold("hydride"), pos="right")
    say(c, x[1], 7.95, bold("bond"), pos="right")
    say(c, x[2], 7.95, r"p$K_\mathrm{a}$", pos="right")
    say(c, x[1], 7.5, "kJ/mol", pos="right", size="small", color="mutedtext")
    say(c, x[2], 7.5, "in acetonitrile", pos="right", size="small", color="mutedtext")
    for n, (f, e, p) in enumerate(sorted(TABLE, key=lambda t: t[2])):
        y = 6.85 - 0.8 * n
        c.segment((5.25, y + 0.4), (13.36, y + 0.4), color="light", width=0.8)
        c.label((x[0], y), rf"\mathrm{{{f}}}", pos="right", gap=0)
        say(c, x[1], y, str(e), pos="right")
        c.polygon([(x[1] + 0.7, y - 0.13), (x[1] + 0.7 + 1.3 * e / 313, y - 0.13), (x[1] + 0.7 + 1.3 * e / 313, y + 0.13), (x[1] + 0.7, y + 0.13)], fill=tint(METAL, 0.6), color=None)
        say(c, x[2], y, str(p), pos="right")
        c.polygon([(x[2] + 0.75, y - 0.13), (x[2] + 0.75 + 1.4 * p / 21.1, y - 0.13), (x[2] + 0.75 + 1.4 * p / 21.1, y + 0.13), (x[2] + 0.75, y + 0.13)], fill=tint(OTHER, 0.55),
                  color=None)


@figure("i3-05-one-molecule-or-two-atoms", size=(FULL, 2.35), aspect="auto", kind="structure",
        alt="Left, a metal M with 16 and a hydrogen molecule sideways, its bond still there, a dashed line from the metal to the middle of the bond: 16 + 2 = 18. Right, a metal M "
            "with 16 and two hydrogen atoms, each with its own line, no line between them: 16 + 1 + 1 = 18.")
def whole(c):
    page(c, FULL, 2.35)
    panel(c, 0.1, 0.1, 6.6, 5.87, "held whole")
    panel(c, 6.85, 0.1, 13.35, 5.87, "split")
    m = (1.6, 3.25)
    p, q = at(m, 1.9, 0.42), at(m, 1.9, -0.42)
    line(c, m, at(m, 1.9, 0), dash="dashed", colour=OTHER)
    line(c, p, q, width=2.6, colour=GIFT)
    hydrogen(c, p, True, 0.25, "small")
    hydrogen(c, q, True, 0.25, "small")
    metal(c, m, r=0.45)
    say(c, 4.0, 3.45, "one neighbour", pos="right", size="small")
    say(c, 4.0, 3.0, "that brings 2", pos="right", size="small")
    say(c, 3.35, 1.5, "$16 + 2 = 18$")
    say(c, 3.35, 0.75, "H to H: 82 pm on tungsten", size="small")
    m = (8.35, 3.25)
    p, q = at(m, 1.35, 0.95), at(m, 1.35, -0.95)
    for h in (p, q):
        line(c, m, h)
        hydrogen(c, h, True, 0.25, "small")
    metal(c, m, r=0.45)
    say(c, 10.7, 3.45, "two neighbours", pos="right", size="small")
    say(c, 10.7, 3.0, "that bring 1 each", pos="right", size="small")
    say(c, 10.1, 1.5, "$16 + 1 + 1 = 18$")
    say(c, 10.1, 0.75, "H to H: over 160 pm", size="small")


@figure("i3-05-metal-gives-until-it-breaks", size=(FULL, 2.6), aspect="auto", kind="orbital",
        alt="Three stages. A metal with a d cloud of four lobes and a hydrogen molecule beside it. An arrow from the d cloud to the molecule gets thicker from left to right, and the "
            "two hydrogen atoms move apart; in the last stage the line between them is gone and each has a line to the metal.")
def gives(c):
    page(c, FULL, 2.6)
    stages = (("gives little", 0.42, 1.2, "bond a little longer"), ("gives more", 0.62, 2.4, "bond weak and long"), ("gives a whole pair", 1.0, 4.0, "no bond left"))
    for k, (title, half, w, words) in enumerate(stages):
        x = 0.05 + 4.48 * k
        panel(c, x, 0.05, x + 4.38, 6.5, title)
        o = (x + 1.35, 3.25)
        d_between(c, o, long=1.05, wide=0.6, signs=False, dark=tint(METAL, 0.62), pale=tint(METAL, 0.9))
        p, q = at(o, 1.95, half), at(o, 1.95, -half)
        for s, h in ((1, p), (-1, q)):
            lobe(c, h, 42 * s, 0.78, 0.5, tint(HYDROGEN, 0.65 if s > 0 else 0.93), HYDROGEN, width=0.9)
        if k < 2:
            line(c, p, q, width=(3.0, 1.6)[k], colour=GIFT)
        else:
            for h in (p, q):
                line(c, o, h, width=2.0)
        for s in (1, -1):
            a = at(o, 0.72, 0.78 * s)
            b = at(o, 1.72, (half + 0.35) * s)
            c.arrow(a, b, color=OTHER, width=w)
        metal(c, o, r=0.32, size="small")
        for h in (p, q):
            hydrogen(c, h, True, 0.21)
        say(c, x + 2.19, 0.95, words, size="small")
        c.arrow((x + 4.0, 3.25), (x + 4.0, 3.25 + half), color="ink", width=0.8)
        c.arrow((x + 4.0, 3.25), (x + 4.0, 3.25 - half), color="ink", width=0.8)
    say(c, 2.24, 0.5, "the molecule is held", size="small")
    say(c, 6.72, 0.5, "somewhere between", size="small")
    say(c, 11.2, 0.5, "two atoms on the metal", size="small")


@figure("i3-05-ruler-of-h-h", size=(FULL, 2.65), aspect="auto", kind="graph",
        alt="A ruler for the distance of two hydrogen atoms from 60 to 200 pm with four fields: held from 80 to 100, stretched from 100 to 125, compressed from 125 to 160, two atoms "
            "beyond 160. Points at 74, 82, 148, 167 and 190 pm.")
def ruler(c):
    page(c, FULL, 2.65)
    x = lambda p: 0.7 + (p - 60) * 12.0 / 140
    y = 2.55
    for a, b, k, one, two in ((80, 100, 0.55, "held as a", "molecule"), (100, 125, 0.7, "stretched", ""), (125, 160, 0.83, "two atoms, still", "pressed together"),
                              (160, 200, 0.93, "two atoms", "")):
        c.polygon([(x(a), y), (x(b), y), (x(b), y + 1.15), (x(a), y + 1.15)], fill=tint(HYDROGEN, k), color="white", width=1.2)
        say(c, (x(a) + x(b)) / 2, y + (0.78 if two else 0.57), one, size="small")
        if two:
            say(c, (x(a) + x(b)) / 2, y + 0.36, two, size="small")
    c.segment((x(60), y), (x(201), y), color="ink", width=1.1)
    for p in range(60, 201, 20):
        c.segment((x(p), y), (x(p), y - 0.12), color="ink", width=1.0)
        say(c, x(p), y - 0.42, f"${p}$", size="small")
    say(c, x(130), y - 1.0, "distance H to H in pm", size="small")
    c.segment((x(74), y), (x(74), y + 1.75), color=EDGE, width=1.0)
    for p, who, high, shift_ in ((74, r"free $\mathrm{H_2}$: 74", 1.95, -0.2), (82, "on tungsten: 82", 2.65, 0.6), (148, "on osmium: 148", 1.95, -0.3), (167, "and 167", 1.95, 0.0),
                                 (190, r"$\mathrm{[ReH_9]^{2-}}$: 190", 2.65, -0.2)):
        c.segment((x(p), y + 1.15), (x(p), y + high - 0.18), color=EDGE, width=1.0)
        c.circle((x(p), y + 1.15), 0.1, fill=OTHER, color=EDGE, width=0.9)
        say(c, x(p) + shift_, y + high, who, size="small")
    say(c, x(130), 0.65, "The borders are made by people. The distances run without a gap.", size="small", color="mutedtext")


@figure("i3-05-check-sort-hydrogens", size=(FULL, 2.2), aspect="auto", kind="drawing",
        alt="Four cards. A: 85 pm by neutrons, splitting with HD 32 Hz. B: 190 pm by neutrons. C: X-rays only, no hydrogen seen, no distance. D: 140 pm by neutrons, "
            "splitting not measured.")
def sort(c):
    page(c, FULL, 2.2)
    cards = (("A", "85 pm", "by neutrons", "splitting H to D:", "32 Hz"), ("B", "190 pm", "by neutrons", "", ""), ("C", "no distance", "X-rays only,", "no hydrogen seen", ""),
             ("D", "140 pm", "by neutrons", "splitting H to D:", "not measured"))
    for k, (n, big, how, a, b) in enumerate(cards):
        x = 0.05 + 3.36 * k
        panel(c, x, 0.05, x + 3.27, 5.5)
        say(c, x + 0.35, 5.1, bold(n))
        m = (x + 1.63, 4.55)
        metal(c, m, r=0.36, size="small")
        say(c, x + 1.63, 3.75, "2 H", size="small")
        say(c, x + 1.63, 2.95, big)
        for i, w in enumerate((how, a, b)):
            if w:
                say(c, x + 1.63, 2.3 - 0.55 * i, w, size="small")

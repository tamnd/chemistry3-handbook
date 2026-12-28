"""I3, Chapter 3, Section 2: giving and taking. fig:cbo-clouds, fig:cbo-give-and-take, fig:cbo-gaps, fig:cbo-moves, fig:cbo-lengths, fig:cbo-check-signs.

The two tones are the two signs, and a small plus or minus stands in each lobe. The still picture of give-and-take shows the first and the last step
of interactive/give-and-take. The four pairs of lengths are those of the record 7230851, from data/I3/carbonyl-bands."""

import math

from _i3 import CARBON, DISC, EDGE, FLOOR, GIFT, METAL, PHOSPHINE, SHORE, SOFT, STAR, bold, ce, curl, page, panel, say
from _i3_03 import CLOUD, METALLIC, ball, bonds, co, d_between, lobe, metal, pi_star, sign
from _i3_complex import Mol, draw
from chb.figlib import FULL, figure, tint

LENGTHS = ((198.3, 115.7, True), (199.2, 115.4, True), (203.0, 115.0, False), (204.2, 114.0, False))      # to metal, to oxygen, phosphine across


def pair(c, p, hue=EDGE, gap=0.16, turned=False):
    """Two electrons as two dots."""
    for s in (-0.5, 0.5):
        c.circle((p[0] + (0 if turned else s * gap), p[1] + (s * gap if turned else 0)), 0.055, fill=hue, color=hue, width=0.6)


def giver(c, p, long=1.25, wide=0.9, dots=True, plus=True):
    """The pair at carbon: a lobe to the left."""
    lobe(c, p, 180, long, wide, tint(CLOUD, 0.45), CLOUD)
    x = p[0] - 0.6 * long
    if plus:
        sign(c, (x + (0.2 if dots else 0), p[1]), True, r=0.07, width=1.1)
    if dots:
        pair(c, (x - 0.12, p[1]), turned=True)


@figure("i3-03-clouds-of-co", size=(FULL, 1.85), aspect="auto", kind="orbital",
        alt="Carbon monoxide three times. Left the full pair at carbon, a lobe that points away from oxygen, with two dots. In the middle an empty cloud with two large lobes "
            "at carbon and two smaller ones at oxygen, standing up; the signs change between the atoms. Right the same cloud, lying flat.")
def clouds(c):
    page(c, FULL, 1.85)
    y = 2.4
    for x0, title, foot in ((0.1, "the pair at carbon", "full: two electrons"), (4.58, "the star, standing up", "empty"), (9.06, "the star, lying flat", "empty")):
        panel(c, x0, 0.12, x0 + 4.3, 4.58, title)
        say(c, x0 + 2.15, 0.5, foot)
    p = (2.15, y)
    giver(c, p, long=1.45, wide=1.05)
    co(c, p, 0, far=1.15, r=0.24)
    p = (6.1, y)
    pi_star(c, p, (p[0] + 1.25, y), big=0.8, small=0.56, long=1.3)
    co(c, p, 0, far=1.25, r=0.22)
    p = (10.58, y)
    q = (p[0] + 1.25, y)
    dark, pale = tint(CLOUD, 0.45), tint(CLOUD, 0.88)
    back, front = ((p, 48, 0.55, 0.92, True), (q, 40, 0.42, 0.72, False)), ((p, 222, 0.72, 1.2, False), (q, 230, 0.52, 0.86, True))
    for things in (back, front):
        for (x, z), way, w, h, plus in things:
            a = math.radians(way)
            if things is front:                                         # the front halves leave the letters free
                x, z = x + 0.17 * math.cos(a), z + 0.17 * math.sin(a)
            lobe(c, (x, z), way, h, w, dark if plus else pale, CLOUD)
            sign(c, (x + 0.62 * h * math.cos(a), z + 0.62 * h * math.sin(a)), plus, r=0.07, width=1.1)
        if things is back:
            co(c, p, 0, far=1.25, r=0.22)
    say(c, 11.21, 3.78, "one half to you, one half away", size="small", color="mutedtext")


@figure("i3-03-give-and-take", size=(FULL, 2.3), aspect="auto", kind="orbital",
        alt="Two pictures of a metal and carbon monoxide. Left, giving: the pair of carbon with two dots goes into an empty lobe of the metal. Right, taking: a full cloud "
            "of the metal with four lobes meets the empty cloud with the star, plus to plus above the line and minus to minus below it, and electrons flow to carbon monoxide.")
def flows(c):
    page(c, FULL, 2.3)
    y = 2.85
    for x0, title, foot in ((0.1, "carbon monoxide gives", "the pair of carbon goes to an empty cloud"), (6.83, "carbon monoxide takes", "a full cloud of the metal leans over")):
        panel(c, x0, 0.12, x0 + 6.53, 5.72, title)
        say(c, x0 + 3.26, 0.5, foot)
    m, p = (1.5, y), (4.35, y)
    lobe(c, m, 0, 1.45, 0.95, "white", METALLIC)
    lobe(c, m, 180, 1.1, 0.75, "white", METALLIC)
    sign(c, (m[0] + 0.95, y), True, r=0.08, width=1.1)
    giver(c, p, long=1.4, wide=0.95)
    metal(c, m)
    co(c, p, 0, far=1.15, r=0.24)
    curl(c, (3.45, y + 0.62), (2.3, y + 0.62), -0.32, hue=GIFT, width=2.0)
    say(c, 2.05, y - 1.0, "empty", size="small")
    say(c, 3.6, y - 1.0, "full", size="small")
    m, p = (8.65, y), (10.85, y)
    d_between(c, m, long=1.45, wide=0.85, at=0.52)
    pi_star(c, p, (p[0] + 1.3, y), big=0.72, small=0.5, long=1.25)
    metal(c, m)
    co(c, p, 0, far=1.3, r=0.22)
    for s in (-1, 1):
        curl(c, (9.6, y + 1.35 * s), (10.6, y + 1.42 * s), 0.18 * s, hue=METAL, width=2.0)
    say(c, 7.05, y + 1.5, "full: two electrons", pos="right", size="small")
    say(c, 12.35, y + 1.25, "empty", size="small")
    for s in (-1, 1):
        c.circle((m[0] + 0.8, y + 0.8 * s), 0.055, fill=EDGE, color=EDGE, width=0.6)


@figure("i3-03-poor-base-good-neighbour", size=(FULL, 2.35), aspect="auto", kind="orbital",
        alt="Two sketches of levels. Left the proton of an acid with an empty level far above the full pair of carbon monoxide: one arrow over a wide gap. Right a metal: a "
            "thin arrow from the pair of carbon monoxide to an empty level, and a thick, short arrow from the full d clouds to the empty cloud with the star just above them.")
def gaps(c):
    page(c, FULL, 2.35)
    low, high = 1.25, 4.35
    for x0, title in ((0.1, "with the proton of an acid"), (6.83, "with a metal")):
        panel(c, x0, 0.12, x0 + 6.53, 5.85, title)
        c.arrow((x0 + 0.3, 0.75), (x0 + 0.3, 5.1), color=SHORE, width=1.0)
        say(c, x0 + 0.42, 5.1, "energy", pos="right", size="small", color="mutedtext")

    def level(x, y, hue, words, over=False, held=False, n=1):
        for k in range(n):
            a = x + 0.62 * (k - (n - 1) / 2)
            c.segment((a - 0.27, y), (a + 0.27, y), color=hue, width=2.4)
            if held:
                pair(c, (a, y + 0.14), hue=hue)
        say(c, x, y + (0.3 if over else -0.3), words, size="small")

    level(1.65, high, METAL, "empty place", over=True)
    level(4.9, low, FLOOR, "pair of " + ce("CO"), held=True)
    c.arrow((4.5, low + 0.2), (2.0, high - 0.15), color=GIFT, width=1.3)
    say(c, 4.6, 3.15, "a wide gap, one arrow")
    level(8.4, high, METAL, "empty cloud", over=True)
    level(8.4, 2.75, METAL, "full d clouds", held=True, n=3)
    level(11.9, 3.7, STAR, "empty, with a star", over=True, n=2)
    level(11.9, low, FLOOR, "pair of " + ce("CO"), held=True)
    c.arrow((11.5, low + 0.25), (8.85, high - 0.15), color=GIFT, width=1.3)
    c.arrow((9.45, 2.85), (11.15, 3.65), color=METAL, width=3.4)
    say(c, 9.35, 1.75, bold("1") + " gives", color=GIFT)
    say(c, 11.75, 4.6, bold("2") + " takes, small gap", color=METAL)


@figure("i3-03-what-moves-where", size=(FULL, 1.5), aspect="auto", kind="drawing",
        alt="A table with two rows. Giving: from the pair at carbon into an empty cloud of the metal; metal to carbon stronger, carbon to oxygen nearly the same; a distance "
            "would show it. Taking: from a full d cloud into the empty cloud with the star; metal to carbon stronger, carbon to oxygen weaker; two distances and a band show it.")
def moves(c):
    page(c, FULL, 1.5)
    top, h = 3.75, 1.2
    c.rounded_rect(0.1, top - 1.05, 13.36, top, 0.06, color=None, fill=SOFT)
    xs = (0.1, 1.3, 3.75, 6.4, 8.35, 10.35, 13.36)
    heads = (("", ""), ("electrons", "come from"), ("electrons", "go into"), ("metal to", "carbon"), ("carbon to", "oxygen"), ("what would", "show it"))
    rows = (("gives", ("the pair", "at carbon"), ("an empty cloud", "of the metal"), ("stronger,", "shorter"), ("nearly", "the same"), ("the distance from", "metal to carbon")),
            ("takes", ("a full d cloud", "of the metal"), ("the empty cloud", "with the star"), ("stronger,", "shorter"), ("weaker,", "longer"), ("both distances,", "and the band")))
    for j, w in enumerate(heads):
        for k, t in enumerate(w):
            if t:
                say(c, xs[j] + 0.15, top - 0.3 - 0.45 * k, bold(t), pos="right")
    for i, row in enumerate(rows):
        y = top - 1.05 - h * (i + 0.5)
        say(c, xs[0] + 0.15, y, bold(row[0]), pos="right", color=GIFT if i == 0 else METAL)
        for j, two in enumerate(row[1:], 1):
            mark = i == 1 and j == 4
            for k, t in enumerate(two):
                say(c, xs[j] + 0.15, y + 0.23 - 0.46 * k, bold(t) if mark else t, pos="right")
        c.segment((xs[0], y - h / 2), (xs[-1], y - h / 2), color="light", width=0.7)
    c.segment((xs[0], top - 1.05), (xs[-1], top - 1.05), color="ink", width=0.9)


def cis_phosphines():
    """The octahedron with two phosphorus atoms side by side, with rounded distances."""
    m = Mol().atom("Mo", (0, 0, 0))
    for w in ((0, 0, 1), (0, 0, -1), (0, 1, 0), (1, 0, 0)):
        m.carbonyl(0, w, 2.0)
    for w in ((0, -1, 0), (-1, 0, 0)):
        m.atom("P", tuple(2.55 * u for u in w), 0)
    return m


@figure("i3-03-two-bonds-two-lengths", size=(FULL, 2.5), aspect="auto", kind="graph",
        alt="Left a molybdenum atom with two phosphorus atoms side by side and four carbon monoxide. Right four points: 198.3 and 199.2 pm to the metal go with 115.7 and 115.4 "
            "to oxygen, across from phosphorus; 203.0 and 204.2 go with 115.0 and 114.0, across from each other. A dashed line at 112.8 is the free molecule.")
def lengths(c):
    page(c, FULL, 2.5)
    at = draw(c, (2.75, 3.3), cis_phosphines(), turn=35, tilt=20, scale=0.62, letters=("P",), stick=2.4)
    for k in (3, 1):                                                    # carbon on the vertical line
        c.circle(at[k], 0.27, fill=None, color="ink", width=1.4)
    for k in (5, 7):
        c.circle(at[k], 0.27, fill=None, color=PHOSPHINE, width=1.4, dash="dashed")
    say(c, 2.75, 0.45, "ring: across from " + ce("CO") + r"\quad dashed: across from " + ce("P"), size="small")
    x = lambda v: 7.0 + (v - 197) / 8.5 * 6.0
    y = lambda v: 1.35 + (v - 112.5) / 3.8 * 4.5
    c.arrow((6.9, 1.25), (13.3, 1.25), color="ink", width=1.0)
    c.arrow((6.9, 1.25), (6.9, 6.0), color="ink", width=1.0)
    for v in (198, 200, 202, 204):
        c.segment((x(v), 1.25), (x(v), 1.15), color="ink", width=0.9)
        say(c, x(v), 0.92, f"${v}$", size="small")
    for v in (113, 114, 115, 116):
        c.segment((6.9, y(v)), (6.8, y(v)), color="ink", width=0.9)
        say(c, 6.72, y(v), f"${v}$", pos="left", size="small")
    say(c, 10.1, 0.42, "metal to carbon, in pm", size="small")
    say(c, 7.05, 6.05, "carbon to oxygen, in pm", pos="right", size="small")
    c.segment((6.9, y(112.8)), (13.2, y(112.8)), color=SHORE, width=1.1, dash="dashed")
    say(c, 7.05, y(112.8) + 0.27, "free " + ce("CO") + ": 112.8", pos="right", size="small", color="mutedtext")
    for a, b, across in LENGTHS:
        p = (x(a), y(b))
        c.circle(p, 0.12, fill=PHOSPHINE if across else "white", color=PHOSPHINE if across else "ink", width=1.6)
    say(c, x(199.2) + 0.3, y(115.62), "across from phosphorus", pos="right", color=PHOSPHINE)
    say(c, x(204.2) - 0.3, y(114.0), "across from " + ce("CO"), pos="left")


@figure("i3-03-check-signs", size=(FULL, 1.5), aspect="auto", kind="orbital",
        alt="Four pictures, metal left and carbon monoxide right. A: a plus lobe of the metal meets the plus lobe of the pair at carbon. B: four lobes of the metal meet the "
            "cloud with the star, plus to plus and minus to minus. C: four lobes of the metal meet the pair at carbon. D: as B, but plus meets minus.")
def check(c):
    page(c, FULL, 1.5)
    y = 1.65
    for k, name in enumerate("ABCD"):
        x0 = 0.1 + 3.36 * k
        panel(c, x0, 0.12, x0 + 3.18, 3.7, name)
        m, p = (x0 + 0.88, y), (x0 + 2.02 + (0.12 if name in "AC" else 0), y)
        if name == "A":
            lobe(c, m, 0, 0.78, 0.6, tint(METALLIC, 0.45), METALLIC)
            lobe(c, m, 180, 0.7, 0.55, tint(METALLIC, 0.45), METALLIC)
            sign(c, (m[0] + 0.5, y), True, r=0.06, width=1.1)
        else:
            d_between(c, m, long=1.02, wide=0.62, turned=name == "D")
        if name in "BD":
            pi_star(c, p, (p[0] + 0.72, y), big=0.5, small=0.34, long=0.95)
        else:
            lobe(c, p, 180, 0.62, 0.6, tint(CLOUD, 0.45), CLOUD)
            sign(c, (p[0] - 0.4, y), True, r=0.06, width=1.1)
        metal(c, m, r=0.2, size="scriptsize")
        ball(c, p, 0.15, CARBON, "C", size="scriptsize")
        bonds(c, (p[0] + 0.15, y), (p[0] + 0.57, y), 3, gap=0.05, width=1.0)
        ball(c, (p[0] + 0.72, y), 0.16, "#C2410C", "O", size="scriptsize")

"""I3, Chapter 13: the square of a metal and three carbon atoms. fig:mts-colours, fig:mts-dance, fig:mts-signs, fig:mts-nothing,
fig:mts-check-colour. The drawings are plans and no shapes of molecules."""

import math

from _i3 import DISC, EDGE, EMPTY, GIFT, METAL, OTHER, SHORE, ce, cross, hook, page, say
from _i3_halves import HUE, between, half, pair, square
from chb.figlib import FULL, figure, tint

START, ONE, TWO = HUE["R"], GIFT, HUE["B"]


@figure("i3-13-square-with-colours", size=(FULL, 2.0), aspect="auto", kind="mechanism",
        alt="Three stages. The metal M holds the half R, and an alkene with the halves R prime and R double prime lies beside it. Then the four are a square with single bonds: M, "
            "R prime, R double prime, R. Then the metal holds R prime, and R double prime and R have left as a new alkene.")
def colours(c):
    page(c, FULL, 2.0)
    y, d = 2.85, 0.65
    r = 0.38
    k = {"r": r}
    pair(c, (0.95, y + d), (0.95, y - d), "M", "R", **k)
    pair(c, (2.95, y + d), (2.95, y - d), "R′", "R″", **k)
    square(c, (6.73, y), ("M", "R′", "R″", "R"), 1.45, r)
    pair(c, (10.4, y + d + 0.05), (11.95, y + d + 0.05), "M", "R′", **k)
    pair(c, (10.4, y - d - 0.05), (11.95, y - d - 0.05), "R", "R″", **k)
    for a, b in ((3.75, 5.35), (8.1, 9.65)):
        c.arrow(((a + b) / 2, y), (b, y), color=METAL, width=2.0)
        c.arrow(((a + b) / 2, y), (a, y), color=METAL, width=2.0)
    for x, words in ((1.95, "two double bonds"), (6.73, "four single bonds"), (11.18, "two double bonds")):
        say(c, x, 0.95, words)
    for x, words in ((1.95, "14 + 2 = 16 with ruthenium"), (6.73, "14"), (11.18, "16")):
        say(c, x, 0.4, words, size="small", color="mutedtext")


def atom(c, p, hue, methyl=None, r=0.32):
    """A carbon atom in the colour of its molecule. methyl is the way in degrees to its methyl group."""
    if methyl is not None:
        a = math.radians(methyl)
        q = (p[0] + 0.78 * math.cos(a), p[1] + 0.78 * math.sin(a))
        c.segment(p, q, color=hue, width=2.0)
        say(c, q[0] + (0.06 if math.cos(a) >= 0 else -0.06), q[1], ce("CH3"), pos="right" if math.cos(a) >= 0 else "left", color=hue)
    half(c, p, "C", hue, r)


@figure("i3-13-dance-of-the-square", size=(FULL, 2.2), aspect="auto", kind="mechanism",
        alt="The first round. The metal holds a CH2, and propene comes with its CH2 end next to it. The square closes. It opens the other way: ethene leaves, with one carbon atom from "
            "the metal and one from propene, and the metal keeps the half with the methyl group.")
def dance(c):
    page(c, FULL, 2.2)
    y, d = 2.95, 0.66
    up, low = y + d, y - d

    def lines(x, w, n):
        M, a, b, g = (x, up), (x, low), (x + w, low), (x + w, up)
        for p, q, m in ((M, a, n[0]), (a, b, n[1]), (b, g, n[2]), (g, M, n[3])):
            if m:
                between(c, p, q, m, 0.32)
        half(c, M, "M", r=0.32)
        atom(c, a, START)
        atom(c, b, ONE)
        atom(c, g, ONE, 35)

    lines(0.75, 1.55, (2, 0, 2, 0))
    lines(5.35, 1.32, (1, 1, 1, 1))
    lines(10.0, 1.32, (0, 2, 0, 2))
    c.arrow((3.55, y), (4.65, y), color=METAL, width=2.0)
    c.arrow((8.15, y), (9.25, y), color=METAL, width=2.0)
    say(c, 1.55, 1.3, "propene comes")
    say(c, 6.0, 1.3, "the square")
    say(c, 10.66, 1.3, "ethene leaves")
    say(c, 0.2, 0.45, "The colour says from which molecule a carbon atom came. H atoms are left out.", pos="right", size="small", color="mutedtext")


def cloud(c, p, angle, long, wide, sign, empty=False):
    """One lobe from p in the direction angle."""
    hue = GIFT if sign > 0 else TWO
    a = math.radians(angle)
    u, w = (math.cos(a), math.sin(a)), (-math.sin(a), math.cos(a))
    pts = []
    for k in range(49):
        t = 2 * math.pi * k / 48
        s = 0.5 * long * (1 - math.cos(t))
        b = 0.5 * wide * math.sin(t) * (0.55 + 0.45 * s / long) * 1.25
        pts.append((p[0] + s * u[0] + b * w[0], p[1] + s * u[1] + b * w[1]))
    c.path(pts, color=hue, width=1.3, fill=tint(hue, 0.9 if empty else 0.6), closed=True, dash="dashed" if empty else "solid")
    m = (p[0] + 0.62 * long * u[0], p[1] + 0.62 * long * u[1])
    say(c, *m, "$+$" if sign > 0 else "$-$", color=hue)


@figure("i3-13-signs-that-fit", size=(FULL, 2.85), aspect="auto", kind="orbital",
        alt="Left: the full cloud of an alkene below has a plus lobe at both upper ends. The empty cloud of a second alkene above it has plus at the left lower end and minus at the "
            "right one. Left the signs fit, right they do not. Right: the empty cloud of a metal carbene has four lobes at the metal and two at carbon. A lobe with plus of the metal and "
            "the plus lobe of carbon both meet the plus ends of the alkene below.")
def signs(c):
    page(c, FULL, 2.85)
    for x, title in ((3.3, "alkene and alkene"), (9.95, "metal carbene and alkene")):
        say(c, x, 6.95, r"\textbf{" + title + "}")
    low, high, w = 1.75, 4.85, 1.0
    for m, metal in ((3.3, False), (9.95, True)):
        a, b = m - w, m + w
        c.segment((a, low), (b, low), color=EDGE, width=2.4)
        for x in (a, b):
            cloud(c, (x, low), 90, 1.15, 0.7, 1)
            cloud(c, (x, low), -90, 1.15, 0.7, -1)
            c.circle((x, low), 0.13, fill=METAL, color=METAL, width=1)
        c.segment((a, high), (b, high), color=EDGE, width=2.4)
        if metal:
            for angle, s in ((45, 1), (135, -1), (225, 1), (315, -1)):
                cloud(c, (a, high), angle, 1.3, 0.72, s, True)
            cloud(c, (b, high), -90, 1.15, 0.7, 1, True)
            cloud(c, (b, high), 90, 1.15, 0.7, -1, True)
            c.circle((a, high), 0.27, fill=DISC, color=EDGE, width=1.3)
            say(c, a, high, "M", size="small")
        else:
            for x, s in ((a, 1), (b, -1)):
                cloud(c, (x, high), -90, 1.15, 0.7, s, True)
                cloud(c, (x, high), 90, 1.15, 0.7, -s, True)
            c.circle((a, high), 0.13, fill=METAL, color=METAL, width=1)
        c.circle((b, high), 0.13, fill=METAL, color=METAL, width=1)
        y = 3.3
        if metal:
            hook(c, a - 0.55, y, 0.2)
            hook(c, b + 0.5, y, 0.2)
        else:
            hook(c, a - 0.5, y, 0.2)
            cross(c, b + 0.5, y, 0.17)
    say(c, 6.6, high, "empty", color=EMPTY)
    say(c, 6.6, low, "full", color="mutedtext")
    say(c, 3.3, 0.25, "one end is pushed back", size="small", color="mutedtext")
    say(c, 9.95, 0.25, "both ends fit", size="small", color="mutedtext")


def pill(c, x, y, name, h=0.62):
    """A half with its formula."""
    w = 1.0 if name == "CH2" else 1.72
    hue = METAL if name == "CH2" else GIFT
    c.rounded_rect(x - w / 2, y - h / 2, x + w / 2, y + h / 2, 0.2, color=hue, width=1.3, fill=tint(hue, 0.82))
    say(c, x, y, ce("CH2") if name == "CH2" else ce("CH-CH3"))
    return w / 2


def joined(c, x, y, a, b, gap=0.34):
    """Two halves with a double line. x is the middle."""
    wide = lambda n: 0.62 if n == "M" else 1.0 if n == "CH2" else 1.72
    whole = wide(a) + gap + wide(b)
    p = x - whole / 2 + wide(a) / 2
    q = x + whole / 2 - wide(b) / 2
    for s in (-0.06, 0.06):
        c.segment((p + wide(a) / 2, y + s), (q - wide(b) / 2, y + s), color=EDGE, width=1.7)
    for z, n in ((p, a), (q, b)):
        if n == "M":
            half(c, (z, y), "M", r=0.28)
        else:
            pill(c, z, y, n)


@figure("i3-13-most-rounds-change-nothing", size=(FULL, 2.45), aspect="auto", kind="mechanism",
        alt="A table with four rows. The metal with CH2 and propene with its CH2 next to it give ethene. With the other end next to it they give propene again. The metal with CH-CH3 gives "
            "but-2-ene or propene again. Two of the four rows give nothing new.")
def nothing(c):
    page(c, FULL, 2.45)
    for x, words in ((1.45, "metal"), (4.9, "propene lies so"), (9.6, "leaves"), (12.15, "new?")):
        say(c, x, 5.85, r"\textbf{" + words + "}")
    c.segment((0.1, 5.5), (13.36, 5.5), color=SHORE, width=0.9)
    e, p = "CH2", "CHCH3"
    for k, (held, near, far) in enumerate(((e, e, p), (e, p, e), (p, p, e), (p, e, p))):
        y = 4.85 - 1.27 * k
        joined(c, 1.45, y, "M", held)
        joined(c, 4.9, y, near, far)
        c.arrow((6.75, y), (7.45, y), color=METAL, width=1.6)
        joined(c, 9.6, y, held, near)
        if held == near:
            hook(c, 12.0, y, 0.22)
        else:
            cross(c, 12.0, y, 0.17)
        c.segment((0.1, y - 0.63), (13.36, y - 0.63), color="light", width=0.7)


@figure("i3-13-check-colour-the-product", size=(FULL, 2.1), aspect="auto", kind="structure",
        alt="A square with M at the upper left corner. Going round with the clock come carbon 1 with a methyl group, carbon 2 with an ethyl group and carbon 3 with only hydrogen. The dashed "
            "line a cuts the bonds M to 3 and 1 to 2. The dashed line b cuts the bonds M to 1 and 2 to 3.")
def check_colour(c):
    page(c, FULL, 2.1)
    o, s = (6.1, 2.75), 1.75
    d = s / 2
    at = [(o[0] - d, o[1] + d), (o[0] + d, o[1] + d), (o[0] + d, o[1] - d), (o[0] - d, o[1] - d)]
    for p, words in ((at[1], "CH3"), (at[2], "CH2-CH3")):
        c.segment(p, (p[0] + 0.85, p[1]), color=EDGE, width=2.0)
        say(c, p[0] + 0.93, p[1], ce(words), pos="right")
    c.segment((o[0] - 1.9, o[1]), (o[0] + 1.9, o[1]), color=OTHER, width=1.6, dash="dashed")
    c.segment((o[0], o[1] - 1.75), (o[0], o[1] + 1.75), color=OTHER, width=1.6, dash="dashed")
    say(c, o[0] - 2.15, o[1], "a", color=OTHER, size="large")
    say(c, o[0], o[1] + 2.0, "b", color=OTHER, size="large")
    square(c, o, ("M", "1", "2", "3"), s, 0.36, hues=(None, METAL, METAL, METAL))
    say(c, 0.2, 0.35, "Hydrogen atoms are left out. Carbon 3 has only hydrogen.", pos="right", size="small", color="mutedtext")
